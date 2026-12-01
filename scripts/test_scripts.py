"""Unit and mocked integration tests for vault linter and Tresor scraper utilities."""

from __future__ import annotations

import logging
import re
import socket
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import requests

try:
    from . import (
        download_high_yield,
        gdrive_utils,
        sync_github_format,
        tresor_scraper,
        verify_vault,
    )
except ImportError:
    import download_high_yield
    import gdrive_utils
    import sync_github_format
    import tresor_scraper
    import verify_vault


class TestVaultValidator(unittest.TestCase):
    """Verify negative/edge-case detection in `verify_vault.py`."""

    def test_multiline_math_breaks_callout_prefix(self) -> None:
        """Ensure unprefixed lines inside callout display math are flagged."""
        bad_callout = "> [!info] Proof\n> $$\nx = 1\n> $$\n"
        errs = verify_vault.check_latex(bad_callout)
        self.assertTrue(
            any("breaks callout prefix" in err for err in errs),
            f"Expected callout math error, got {errs}",
        )

    def test_valid_multiline_callout_math_passes(self) -> None:
        """Ensure properly `>`-prefixed multiline display math inside callouts passes."""
        good_callout = "> [!info] Proof\n> $$\n> x = 1\n> $$\n"
        self.assertEqual(verify_vault.check_latex(good_callout), [])

    def test_mindmap_comparison_operator_rejected(self) -> None:
        """Ensure raw `<`/`>`/`<=`/`>=` operators are flagged anywhere in `mindmap`."""
        bad_mm = (
            "```mermaid\n"
            "mindmap\n"
            "  root((Topic A <= B))\n"
            "    Node 0 <= alpha <= C\n"
            "    Node2 x > y\n"
            "```\n"
        )
        errs = verify_vault.check_mermaid(bad_mm)
        self.assertEqual(len(errs), 3, f"Expected 3 comparison errors, got {errs}")

    def test_github_alerts_and_markdown_conversion(self) -> None:
        """Verify Obsidian-to-GitHub alert and relative link conversion."""
        stem_map = {
            "_Master_Index_and_Graph": "_Master_Index_and_Graph.md",
            "01_Sample": "01_Track/01_Sample.md",
            "02_Target": "02_Track/02_Target.md",
        }
        obsidian_note = (
            "---\n"
            "tags: [test]\n"
            "aliases: [Sample]\n"
            "module: CRP\n"
            "importance: high\n"
            "status: complete\n"
            "---\n"
            "# Heading One\n\n"
            "> [!abstract] Exam Focus\n"
            "> See [[02_Target#My Proof (A/B)|Target Proof]] and [[_Master_Index_and_Graph]].\n"
        )
        converted = sync_github_format.convert_note_to_github(
            obsidian_note, "01_Track/01_Sample.md", stem_map
        )
        self.assertIn("> [!IMPORTANT]\n> **Exam Focus**", converted)
        self.assertIn("[Target Proof](../02_Track/02_Target.md#my-proof-ab)", converted)
        self.assertIn(
            "[_Master_Index_and_Graph](../_Master_Index_and_Graph.md)", converted
        )
        self.assertNotIn("[[", converted)

        bad_alert = "> [!abstract] Unsupported on GitHub\n> Body\n"
        alert_errs = verify_vault.check_github_alerts(bad_alert)
        self.assertEqual(len(alert_errs), 2)

        good_alert = "> [!NOTE]\n> **Intuition**\n> Clear explanation.\n"
        self.assertEqual(verify_vault.check_github_alerts(good_alert), [])


class TestScraperUtilities(unittest.TestCase):
    """Verify `gdrive_utils`, `tresor_scraper`, and `download_high_yield` offline/mocked paths."""

    def test_flatten_files_recursive(self) -> None:
        """Verify nested folder/file trees flatten into relative paths."""
        tree = [
            {
                "type": "folder",
                "name": "cours",
                "children": [
                    {"type": "file", "name": "ch1.pdf", "id": "id1", "url": "u1"},
                    {"type": "error", "name": "timeout"},
                ],
            },
            {"type": "file", "name": "emd.pdf", "id": "id2"},
        ]
        self.assertEqual(
            gdrive_utils.flatten_files(tree),
            [("cours/ch1.pdf", "id1", "u1"), ("emd.pdf", "id2", "")],
        )

    def test_download_gdrive_file_paths(self) -> None:
        """Verify cache hit, confirm interstitial, HTTP 404 warning, and network error handling."""
        with tempfile.TemporaryDirectory() as tmpdir:
            tmp = Path(tmpdir)
            cached = tmp / "cached.pdf"
            cached.write_bytes(b"x" * 600)
            with mock.patch("requests.get") as mget:
                self.assertTrue(gdrive_utils.download_gdrive_file("f1", cached))
                mget.assert_not_called()

            # Confirm interstitial followed by binary PDF bytes
            interstitial = mock.Mock(
                status_code=200,
                headers={"content-type": "text/html"},
                content=b'<form action="...confirm=abc123">...</form>',
            )
            pdf_resp = mock.Mock(
                status_code=200,
                headers={"content-type": "application/pdf"},
                content=b"%PDF-1.7 " + b"0" * 600,
            )
            dest = tmp / "sub" / "doc.pdf"
            with mock.patch(
                "requests.get", side_effect=[interstitial, pdf_resp]
            ) as mget:
                self.assertTrue(gdrive_utils.download_gdrive_file("f2", dest))
                self.assertEqual(mget.call_count, 2)
                self.assertIn("confirm=abc123", mget.call_args_list[1].args[0])
                self.assertTrue(dest.exists())

            # HTTP 404 logs warning and returns False
            not_found = mock.Mock(
                status_code=404,
                headers={"content-type": "text/html"},
                content=b"Not Found",
            )
            with (
                mock.patch("requests.get", return_value=not_found),
                self.assertLogs(gdrive_utils.logger, level=logging.WARNING),
            ):
                self.assertFalse(
                    gdrive_utils.download_gdrive_file("f3", tmp / "miss.pdf")
                )

            # RequestException logs warning and returns False
            with (
                mock.patch("requests.get", side_effect=requests.Timeout("timed out")),
                self.assertLogs(gdrive_utils.logger, level=logging.WARNING),
            ):
                self.assertFalse(
                    gdrive_utils.download_gdrive_file("f4", tmp / "timeout.pdf")
                )

    def test_list_gdrive_folder_mocked_and_dns_fallback(self) -> None:
        """Verify HTML folder parsing, network error logging, and DNS fallback behavior."""
        html = (
            '<div class="flip-entry">'
            '<a href="https://drive.google.com/file/d/FILE123/view">'
            '<span class="flip-entry-title">Course.pdf</span></a></div>'
        )
        ok_resp = mock.Mock(status_code=200, text=html)
        with mock.patch("requests.get", return_value=ok_resp):
            items = tresor_scraper.list_gdrive_folder("ROOT1")
        self.assertEqual(
            items,
            [
                {
                    "type": "file",
                    "name": "Course.pdf",
                    "id": "FILE123",
                    "url": "https://drive.google.com/file/d/FILE123/view",
                }
            ],
        )

        with (
            mock.patch("requests.get", side_effect=requests.ConnectionError("offline")),
            self.assertLogs(tresor_scraper.logger, level=logging.WARNING),
        ):
            err_items = tresor_scraper.list_gdrive_folder("ROOT2")
        self.assertEqual(err_items[0]["type"], "error")

        with mock.patch.object(
            tresor_scraper,
            "_ORIG_GETADDRINFO",
            side_effect=[socket.gaierror("DNS fail"), [("ok",)]],
        ) as m_orig:
            res = tresor_scraper._patched_getaddrinfo("tresor.cse.club", 443)
            self.assertEqual(res, [("ok",)])
            self.assertEqual(m_orig.call_args_list[1].args[0], "168.119.149.59")

    def test_want_file_filters(self) -> None:
        """Verify high-yield curriculum filter logic."""
        self.assertFalse(download_high_yield.want_file("1CS_RO", "cours", "notes.txt"))
        self.assertTrue(
            download_high_yield.want_file("1CS_RO", "cours", "2024-2025/ro.pdf")
        )
        self.assertFalse(
            download_high_yield.want_file("1CS_RO", "cours", "2018-2019/ro.pdf")
        )
        self.assertTrue(download_high_yield.want_file("2CS_SID_MASD", "emd", "any.pdf"))
        self.assertFalse(
            download_high_yield.want_file("UNKNOWN_MOD", "cours", "any.pdf")
        )

    def test_portable_paths_and_no_private_path_leaks(self) -> None:
        """Verify repo scripts use relative paths and zero local paths/usernames leak."""
        repo_root = Path(__file__).resolve().parent.parent
        self.assertEqual(
            verify_vault.resolve_vault_dir([]),
            (repo_root / "ESI_Concours_AI_2026_Upgraded").resolve(),
        )
        self.assertEqual(gdrive_utils.OUT_DIR, repo_root / "_sources")

        forbidden_patterns = (
            re.compile(r"(?<![A-Za-z])[A-Za-z]:[/\\](?=[A-Za-z0-9_~.-])"),
            re.compile(r"[/\\](?:Users|home)[/\\][A-Za-z0-9_.-]+"),
            re.compile(r"\.\.[\\/](?:PHD|Obsidian)", re.IGNORECASE),
        )
        text_exts = {".md", ".py", ".toml", ".txt", ""}
        for path in repo_root.rglob("*"):
            if (
                not path.is_file()
                or ".git" in path.parts
                or "__pycache__" in path.parts
                or ".ruff_cache" in path.parts
            ):
                continue
            if path.suffix not in text_exts:
                continue
            content = path.read_text(encoding="utf-8")
            rel = path.relative_to(repo_root)
            for pat in forbidden_patterns:
                self.assertIsNone(
                    pat.search(content),
                    f"Forbidden absolute/local path pattern {pat.pattern!r} found in {rel}",
                )

    def test_repo_vault_clean_and_github_formatted(self) -> None:
        """Verify GitHub vault passes linter and excludes unrequested extra modules."""
        repo_root = Path(__file__).resolve().parent.parent
        vault_dir = repo_root / "ESI_Concours_AI_2026_Upgraded"
        self.assertEqual(
            verify_vault.main(["--vault", str(vault_dir), "--format", "github"]), 0
        )
        banned_mod = re.compile(r"\b(?:ALSDD|TPGO|MLA|OPTM|3CS[_ ]ML|3CS[_ ]IA)\b")
        targets = [repo_root / "README.md", *sorted(vault_dir.rglob("*.md"))]
        for path in targets:
            match = banned_mod.search(path.read_text(encoding="utf-8"))
            self.assertIsNone(
                match,
                f"Unrequested module {match.group(0) if match else ''} leaked into {path.relative_to(repo_root)}",
            )

    def test_exam_structure_weights_and_durations(self) -> None:
        """Verify two-exam weighted structure (Coeff 1 vs Coeff 3) and 28-note count."""
        repo_root = Path(__file__).resolve().parent.parent
        vault_dir = repo_root / "ESI_Concours_AI_2026_Upgraded"
        md_files = list(vault_dir.rglob("*.md"))
        self.assertEqual(len(md_files), 28)

        for rel in (
            "README.md",
            "ESI_Concours_AI_2026_Upgraded/_Master_Index_and_Graph.md",
            "ESI_Concours_AI_2026_Upgraded/03_ESI_Concours_Practice/Concours_Repeated_Topics_Analysis.md",
        ):
            text = (repo_root / rel).read_text(encoding="utf-8")
            self.assertIn("Épreuve Commune", text)
            self.assertIn("Épreuve de Spécialité", text)
            self.assertRegex(text, r"Coeff(?:icient)?\s*1")
            self.assertRegex(text, r"Coeff(?:icient)?\s*3")
            self.assertIn("1h30", text)
            self.assertIn("2h00", text)
            self.assertIn("3h00", text)
            self.assertNotRegex(text, r"12h00|13h30|14h00|16h00")

    def test_verify_vault_rejects_escaped_pipe_in_table_math(self) -> None:
        r"""Verify table inline math rejects `|` and `\|` while allowing `\Vert`."""
        bad_body = (
            "| Col | Formula |\n"
            "| :--- | :--- |\n"
            r"| KL | $\text{KL}(P \| Q)$ |"
            "\n"
        )
        errs = verify_vault.check_latex(bad_body)
        self.assertTrue(
            any("GFM rendering" in err for err in errs),
            f"Expected table pipe error for '\\|', got: {errs}",
        )

        good_body = (
            "| Col | Formula |\n"
            "| :--- | :--- |\n"
            r"| KL | $\text{KL}(P \Vert Q)$ |"
            "\n"
        )
        self.assertEqual(verify_vault.check_latex(good_body), [])


if __name__ == "__main__":
    unittest.main(verbosity=2)

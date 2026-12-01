"""Targeted high-yield Tresor CSE PDF downloader using gdrive_index.json."""

from __future__ import annotations

import concurrent.futures
import json
import logging
import re

try:
    from .gdrive_utils import GDRIVE_DIR, OUT_DIR, download_gdrive_file, flatten_files
except ImportError:
    from gdrive_utils import GDRIVE_DIR, OUT_DIR, download_gdrive_file, flatten_files


def want_file(mod: str, cat: str, rel: str) -> bool:
    """Return True if a file path matches high-yield ESI Concours curriculum filters."""
    low = rel.lower()
    if not low.endswith(".pdf"):
        return False
    predicates: dict[str, bool] = {
        "1CS_RO": (
            any(yr in low for yr in ("2024-2025", "2026-2027", "2022-2023"))
            and cat in ("cours", "td", "emd")
        ),
        "1CS_THP": any(
            tok in low
            for tok in (
                "calculabilit",
                "2022",
                "2023",
                "2024",
                "2025",
                "corrige",
                "corrigé",
            )
        ),
        "2CS_SID_MASD": True,
        "2CS_SID_ANAD": cat == "cours"
        or any(
            tok in low
            for tok in (
                "2022",
                "2023",
                "2024",
                "2025",
                "2026",
                "solution_td",
                "td1",
                "td2",
            )
        ),
        "2CS_SID_TOAI": any(
            tok in low for tok in ("2025-2026", "2021-2022", "examen", "document")
        ),
        "2CS_SIQ_OPTM": any(
            tok in low
            for tok in ("2020", "2022", "2023", "2024", "question-de-cours", "p1/pl")
        ),
        "3CS_Machine_Learning": True,
        "3CS_Intelligence_Artificielle": True,
    }
    return predicates.get(mod, False)


def main() -> None:
    """Download filtered high-yield Tresor CSE PDFs from `gdrive_index.json`."""
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    tree = json.loads((OUT_DIR / "gdrive_index.json").read_text(encoding="utf-8"))
    target_mods = (
        "1CS_RO",
        "1CS_THP",
        "2CS_SID_MASD",
        "2CS_SID_ANAD",
        "2CS_SID_TOAI",
        "2CS_SIQ_OPTM",
        "3CS_Machine_Learning",
        "3CS_Intelligence_Artificielle",
    )
    jobs = []
    for mod in target_mods:
        for cat, items in tree.get(mod, {}).items():
            for rel, fid, _ in flatten_files(items):
                if want_file(mod, cat, rel):
                    safe_rel = re.sub(r'[<>:"|?*]', "_", rel)
                    dest = GDRIVE_DIR / mod / cat / safe_rel
                    jobs.append((fid, dest, mod))
    print(f"Selected {len(jobs)} high-yield PDFs across modules.", flush=True)
    ok = 0
    with concurrent.futures.ThreadPoolExecutor(max_workers=16) as ex:
        futs = [ex.submit(download_gdrive_file, fid, dest) for fid, dest, _ in jobs]
        for fut in concurrent.futures.as_completed(futs):
            if fut.result():
                ok += 1
    print(f"Downloaded/cached {ok}/{len(jobs)} high-yield PDFs.", flush=True)


if __name__ == "__main__":
    main()

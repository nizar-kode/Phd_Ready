"""Automated verification suite for ESI_Concours_AI_2026_Upgraded (Obsidian & GitHub)."""

from __future__ import annotations

import argparse
import os
import pathlib
import posixpath
import re
import unicodedata

import yaml

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
DEFAULT_VAULT = REPO_ROOT / "ESI_Concours_AI_2026_Upgraded"

REQUIRED_FM_KEYS = ("tags", "aliases", "module", "importance", "status")
GITHUB_ALERT_TAGS = frozenset({"NOTE", "TIP", "IMPORTANT", "WARNING", "CAUTION"})


def strip_code(text: str) -> str:
    """Remove fenced code blocks and inline code spans from Markdown text."""
    text = re.sub(r"```[\s\S]*?```", "", text)
    text = re.sub(r"`[^`\n]+`", "", text)
    return text


def extract_frontmatter(text: str) -> tuple[dict | None, str]:
    """Parse leading YAML frontmatter and return `(metadata, body)`."""
    match = re.match(r"^---\r?\n([\s\S]*?)\r?\n---\r?\n([\s\S]*)$", text)
    if not match:
        return None, text
    return yaml.safe_load(match.group(1)), match.group(2)


def extract_headings(body: str) -> set[str]:
    """Return the set of Markdown headings outside fenced code blocks."""
    clean = re.sub(r"```[\s\S]*?```", "", body)
    headings = set()
    for line in clean.splitlines():
        match = re.match(r"^#{1,6}\s+(.*)$", line)
        if match:
            headings.add(match.group(1).strip())
    return headings


def github_heading_slug(heading: str) -> str:
    """Compute GitHub Flavored Markdown anchor slug from raw Markdown heading text."""
    text = re.sub(r"`([^`]*)`", r"\1", heading)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"<[^>]+>", "", text)
    text = text.replace("$", "")
    text = text.strip().lower()
    out: list[str] = []
    for ch in text:
        if ch == " ":
            out.append("-")
        elif ch == "-" or ch == "_" or unicodedata.category(ch)[0] in ("L", "N"):
            out.append(ch)
    return "".join(out)


def extract_github_slugs(body: str) -> set[str]:
    """Return the set of GitHub anchor slugs for all headings outside code blocks."""
    clean = re.sub(r"```[\s\S]*?```", "", body)
    slugs: set[str] = set()
    seen: dict[str, int] = {}
    for line in clean.splitlines():
        match = re.match(r"^#{1,6}\s+(.*)$", line)
        if match:
            base = github_heading_slug(match.group(1).strip())
            idx = seen.get(base, 0)
            slug = base if idx == 0 else f"{base}-{idx}"
            seen[base] = idx + 1
            slugs.add(slug)
    return slugs


def check_latex(body: str) -> list[str]:
    """Validate LaTeX delimiters, braces, table pipes, callouts, and draft leaks."""
    errs: list[str] = []
    clean = strip_code(body)

    dd_count = clean.count("$$")
    if dd_count % 2 != 0:
        errs.append(f"Unbalanced $$ delimiters (count={dd_count})")

    for idx, block in enumerate(re.findall(r"\$\$([\s\S]*?)\$\$", clean), 1):
        cleaned_blk = block.replace(r"\{", "").replace(r"\}", "")
        if cleaned_blk.count("{") != cleaned_blk.count("}"):
            errs.append(
                f"Unbalanced braces in $$ block #{idx}: {{={cleaned_blk.count('{')} }}={cleaned_blk.count('}')}"
            )
        if not block.strip():
            errs.append(f"Empty $$ block #{idx}")

    no_dd = re.sub(r"\$\$[\s\S]*?\$\$", "", clean)
    no_dd_esc = no_dd.replace(r"\$", "")

    for lineno, line in enumerate(no_dd_esc.splitlines(), 1):
        count = line.count("$")
        if count % 2 != 0:
            errs.append(f"Unbalanced inline $ on body line {lineno}: {line[:80]!r}")
            continue
        for seg in re.findall(r"\$([^$\n]+)\$", line):
            if seg.startswith(" ") or seg.endswith(" "):
                errs.append(
                    f"Leading/trailing space in inline math line {lineno}: ${seg}$"
                )
            stripped_seg = seg.replace(r"\{", "").replace(r"\}", "")
            if stripped_seg.count("{") != stripped_seg.count("}"):
                errs.append(f"Unbalanced braces in inline math line {lineno}: ${seg}$")

    begins = re.findall(r"\\begin\{([^}]+)\}", clean)
    ends = re.findall(r"\\end\{([^}]+)\}", clean)
    if sorted(begins) != sorted(ends):
        errs.append(f"Mismatched LaTeX environments: begins={begins} vs ends={ends}")
    lefts = len(re.findall(r"\\left(?![a-zA-Z])", clean))
    rights = len(re.findall(r"\\right(?![a-zA-Z])", clean))
    if lefts != rights:
        errs.append(f"Mismatched \\left/\\right count: {lefts} vs {rights}")

    in_code = False
    in_dd = False
    in_callout = False
    for lineno, line in enumerate(body.splitlines(), 1):
        stripped = line.strip()
        if stripped.startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        if stripped.startswith("|"):
            if "$$" in stripped:
                errs.append(f"Display math $$ inside table on line {lineno}")
            for match in re.finditer(r"\$([^$\n]+)\$", line):
                if "|" in match.group(1):
                    errs.append(
                        f"Pipe '|' or '\\|' inside table math on line {lineno} breaks GFM rendering (use \\Vert, \\mid, or \\lvert/\\rvert): {match.group(0)}"
                    )
        if in_dd and in_callout and not stripped.startswith(">"):
            errs.append(f"Multiline $$ breaks callout prefix on line {lineno}")
        if stripped.startswith("> [!"):
            in_callout = True
        elif in_callout and not stripped.startswith(">"):
            in_callout = False
        if "$$" in line and line.count("$$") % 2 == 1:
            in_dd = not in_dd
        line_no_code = re.sub(r"`[^`\n]+`", "", line)
        for pat in (
            r"\bWait:",
            r"\bwait:",
            r"Let's check",
            r"\bTODO\b",
            r"\bFIXME\b",
            r"carefully check",
        ):
            if re.search(pat, line_no_code):
                errs.append(
                    f"Draft monologue leak ({pat}) on line {lineno}: {line[:80]!r}"
                )
    return errs


def check_mermaid(body: str) -> list[str]:
    """Validate Mermaid `graph`/`flowchart`/`mindmap` syntax and risky characters."""
    errs: list[str] = []
    blocks = re.findall(r"```mermaid\r?\n([\s\S]*?)```", body)
    for idx, blk in enumerate(blocks, 1):
        lines = [line for line in blk.splitlines() if line.strip()]
        if not lines:
            errs.append(f"Empty mermaid block #{idx}")
            continue
        first = lines[0].strip()
        if not any(first.startswith(k) for k in ("mindmap", "graph ", "flowchart ")):
            errs.append(f"Mermaid block #{idx} unsupported header: {first!r}")
        if first.startswith(("graph ", "flowchart ")):
            if blk.count("[") != blk.count("]"):
                errs.append(f"Mermaid block #{idx} unbalanced [ ]")
            if blk.count('"') % 2 != 0:
                errs.append(f"Mermaid block #{idx} unbalanced quotes")
            subs = len(re.findall(r"^\s*subgraph\b", blk, flags=re.MULTILINE))
            ends = len(re.findall(r"^\s*end\s*$", blk, flags=re.MULTILINE))
            if subs != ends:
                errs.append(
                    f"Mermaid block #{idx} subgraph/end mismatch ({subs} vs {ends})"
                )
            for elab in re.findall(r"\|([^|\n]+)\|", blk):
                if '"' in elab:
                    errs.append(
                        f"Mermaid block #{idx} quote inside edge label |{elab}|"
                    )
        elif first == "mindmap":
            roots = [line for line in lines[1:] if "root(" in line]
            if len(roots) != 1:
                errs.append(
                    f"Mindmap block #{idx} must have exactly 1 root(), found {len(roots)}"
                )
            base_indent = len(lines[1]) - len(lines[1].lstrip(" "))
            for lno, line in enumerate(lines[1:], 2):
                indent = len(line) - len(line.lstrip(" "))
                if indent < base_indent or (indent - base_indent) % 2 != 0:
                    errs.append(
                        f"Mindmap block #{idx} line {lno} odd indentation ({indent}): {line!r}"
                    )
                stripped = line.strip()
                if any(tok in stripped for tok in ("<=", ">=", "<", ">")):
                    errs.append(
                        f"Mindmap block #{idx} line {lno} has raw comparison operator (<, >, <=, >=): {stripped!r}"
                    )
                if stripped.startswith("root("):
                    continue
                if any(ch in stripped for ch in ("(", ")", "[", "]", "{", "}", ";")):
                    errs.append(
                        f"Mindmap block #{idx} line {lno} has risky syntax chars: {stripped!r}"
                    )
    return errs


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Verify YAML frontmatter, LaTeX, Mermaid, alerts, and links in the vault."
    )
    parser.add_argument(
        "--vault",
        type=pathlib.Path,
        default=None,
        help="Path to ESI_Concours_AI_2026_Upgraded directory (defaults to repo folder).",
    )
    parser.add_argument(
        "--format",
        choices=("auto", "obsidian", "github"),
        default="auto",
        help="Validation format: obsidian (wikilinks), github (relative .md links + GFM alerts), or auto.",
    )
    return parser


def resolve_vault_dir(argv: list[str] | None = None) -> pathlib.Path:
    """Resolve the vault directory from CLI flags, env var, or repo default."""
    args = _build_parser().parse_args(argv)
    if args.vault is not None:
        return args.vault.resolve()
    env_dir = os.environ.get("ESI_VAULT_DIR")
    if env_dir:
        return pathlib.Path(env_dir).resolve()
    return DEFAULT_VAULT


def check_github_alerts(body: str) -> list[str]:
    """Validate that callout tags follow GitHub Alert syntax (`> [!NOTE|TIP|IMPORTANT|WARNING|CAUTION]`)."""
    errs: list[str] = []
    in_code = False
    for lineno, line in enumerate(body.splitlines(), 1):
        stripped = line.strip()
        if stripped.startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        match = re.match(r"^>\s*\[!([^\]]+)\](.*)$", stripped)
        if match:
            tag = match.group(1).strip()
            trailing = match.group(2).strip()
            if tag not in GITHUB_ALERT_TAGS:
                errs.append(f"Unsupported GitHub alert [!{tag}] on line {lineno}")
            if trailing:
                errs.append(
                    f"GitHub alert [!{tag}] must not have inline title {trailing!r} on line {lineno}"
                )
    return errs


def main(argv: list[str] | None = None) -> int:
    """Run full lint, frontmatter, LaTeX, Mermaid, and link checks on the vault."""
    args = _build_parser().parse_args(argv)
    upgraded = (
        args.vault.resolve()
        if args.vault is not None
        else (
            pathlib.Path(os.environ["ESI_VAULT_DIR"]).resolve()
            if os.environ.get("ESI_VAULT_DIR")
            else DEFAULT_VAULT
        )
    )
    md_files = sorted(upgraded.rglob("*.md"))
    if not md_files:
        print("FATAL: No markdown files found in", upgraded)
        return 1

    stems = {p.stem: p for p in md_files}
    rel_map = {p.relative_to(upgraded).as_posix(): p for p in md_files}
    headings_map: dict[str, set[str]] = {}
    slugs_map: dict[str, set[str]] = {}
    texts: dict[pathlib.Path, str] = {}
    has_wikilinks = False
    has_md_links = False

    for p in md_files:
        txt = p.read_text(encoding="utf-8")
        texts[p] = txt
        _, body = extract_frontmatter(txt)
        clean_body = strip_code(body)
        if re.search(r"\[\[[^\]]+\]\]", clean_body):
            has_wikilinks = True
        if re.search(r"\[[^\]]+\]\([^)#\s]+\.md(?:#[^)]+)?\)", clean_body):
            has_md_links = True
        headings_map[p.stem] = extract_headings(body)
        rel_posix = p.relative_to(upgraded).as_posix()
        slugs_map[rel_posix] = extract_github_slugs(body)

    fmt = args.format
    if fmt == "auto":
        fmt = "github" if (has_md_links and not has_wikilinks) else "obsidian"

    inbound_stems: dict[str, int] = {stem: 0 for stem in stems}
    inbound_rels: dict[str, int] = {rel: 0 for rel in rel_map}
    all_errors: list[str] = []

    for p in md_files:
        rel = p.relative_to(upgraded).as_posix()
        txt = texts[p]

        for bad in ("Ã©", "Ã¨", "Ã ", "Ãª", "â†’", "â‰¤"):
            if bad in txt:
                all_errors.append(f"[{rel}] Mojibake token {bad!r} found")

        fm, body = extract_frontmatter(txt)
        if not isinstance(fm, dict):
            all_errors.append(f"[{rel}] Missing or invalid YAML frontmatter")
        else:
            for k in REQUIRED_FM_KEYS:
                if k not in fm or not fm[k]:
                    all_errors.append(f"[{rel}] Missing frontmatter key {k!r}")

        for err in check_latex(body):
            all_errors.append(f"[{rel}] LaTeX: {err}")

        for err in check_mermaid(body):
            all_errors.append(f"[{rel}] Mermaid: {err}")

        clean_body = strip_code(body)

        if fmt == "obsidian":
            links = re.findall(r"\[\[([^\]]+)\]\]", clean_body)
            for raw in links:
                target_part = raw.split("|", 1)[0]
                if "#" in target_part:
                    note_name, anchor = target_part.split("#", 1)
                    note_name, anchor = note_name.strip() or p.stem, anchor.strip()
                    if (
                        note_name in headings_map
                        and anchor not in headings_map[note_name]
                    ):
                        all_errors.append(
                            f"[{rel}] Missing heading anchor #{anchor} in [[{raw}]]"
                        )
                else:
                    note_name = target_part.strip()
                if note_name not in stems:
                    all_errors.append(f"[{rel}] Dangling wikilink: [[{raw}]]")
                elif note_name != p.stem:
                    inbound_stems[note_name] += 1
        else:
            for raw in re.findall(r"\[\[([^\]]+)\]\]", clean_body):
                all_errors.append(
                    f"[{rel}] Raw Obsidian wikilink not allowed in GitHub format: [[{raw}]]"
                )
            for err in check_github_alerts(body):
                all_errors.append(f"[{rel}] Alert: {err}")
            cur_dir = pathlib.PurePosixPath(rel).parent.as_posix()
            for match in re.finditer(r"\[[^\]]+\]\(([^)\s]+)\)", clean_body):
                href = match.group(1)
                if href.startswith(("http://", "https://", "mailto:", "#")):
                    if href.startswith("#"):
                        anchor_slug = href[1:]
                        if anchor_slug not in slugs_map[rel]:
                            all_errors.append(
                                f"[{rel}] Missing self-link anchor #{anchor_slug}"
                            )
                    continue
                target_path, _, anchor_slug = href.partition("#")
                if not target_path.endswith(".md"):
                    continue
                resolved = (
                    posixpath.normpath(posixpath.join(cur_dir, target_path))
                    if cur_dir != "."
                    else posixpath.normpath(target_path)
                )
                if resolved not in rel_map:
                    all_errors.append(
                        f"[{rel}] Broken relative Markdown link: ({href}) -> {resolved}"
                    )
                    continue
                if anchor_slug and anchor_slug not in slugs_map[resolved]:
                    all_errors.append(
                        f"[{rel}] Missing GitHub heading anchor #{anchor_slug} in ({href})"
                    )
                if resolved != rel:
                    inbound_rels[resolved] += 1

    if fmt == "obsidian":
        for stem, cnt in sorted(inbound_stems.items()):
            if cnt == 0 and stem != "_Master_Index_and_Graph":
                all_errors.append(f"[ORPHAN] Note {stem}.md has 0 inbound wikilinks")
    else:
        for rel, cnt in sorted(inbound_rels.items()):
            if cnt == 0 and rel != "_Master_Index_and_Graph.md":
                all_errors.append(
                    f"[ORPHAN] Note {rel} has 0 inbound Markdown links"
                )

    print(f"Verified {len(md_files)} notes in {upgraded.name} (format={fmt})")
    if all_errors:
        print(f"\nFOUND {len(all_errors)} ISSUES:")
        for err in all_errors:
            print("  -", err)
        return 1
    print("ALL CHECKS PASSED (0 errors, 0 orphans, 0 broken anchors)!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Export an Obsidian-formatted ESI_Concours_AI_2026_Upgraded vault to GitHub Markdown."""

from __future__ import annotations

import argparse
import pathlib
import posixpath
import re

try:
    from scripts.verify_vault import github_heading_slug
except ImportError:  # pragma: no cover
    from verify_vault import github_heading_slug  # type: ignore[no-redef]

CALLOUT_MAP = {
    "abstract": "IMPORTANT",
    "summary": "IMPORTANT",
    "tldr": "IMPORTANT",
    "important": "IMPORTANT",
    "info": "NOTE",
    "note": "NOTE",
    "example": "NOTE",
    "tip": "TIP",
    "hint": "TIP",
    "warning": "WARNING",
    "attention": "WARNING",
    "caution": "CAUTION",
    "danger": "CAUTION",
}


def build_stem_map(vault_dir: pathlib.Path) -> dict[str, str]:
    """Map note stems to POSIX paths relative to `vault_dir`."""
    return {
        p.stem: p.relative_to(vault_dir).as_posix()
        for p in sorted(vault_dir.rglob("*.md"))
    }


def _convert_wikilink(raw: str, current_rel: str, stem_map: dict[str, str]) -> str:
    """Convert a single `[[...]]` token into a relative GitHub Markdown link."""
    target_part, has_pipe, display = raw.partition("|")
    target_part = target_part.strip()

    if "#" in target_part:
        note_name, heading = target_part.split("#", 1)
        note_name = note_name.strip()
        heading = heading.strip()
        slug = github_heading_slug(heading)
    else:
        note_name = target_part
        heading = ""
        slug = ""

    label = (
        display.strip()
        if has_pipe and display.strip()
        else (
            f"{note_name} ({heading})"
            if note_name and heading
            else (heading or note_name)
        )
    )

    if not note_name:
        return f"[{label}](#{slug})" if slug else label

    if note_name not in stem_map:
        raise ValueError(f"[{current_rel}] Cannot resolve wikilink [[{raw}]]")

    target_rel = stem_map[note_name]
    cur_dir = pathlib.PurePosixPath(current_rel).parent.as_posix()
    if target_rel == current_rel and slug:
        href = f"#{slug}"
    else:
        rel_href = (
            posixpath.relpath(target_rel, cur_dir) if cur_dir != "." else target_rel
        )
        href = f"{rel_href}#{slug}" if slug else rel_href
    return f"[{label}]({href})"


def _convert_line_outside_inline_code(
    line: str, current_rel: str, stem_map: dict[str, str]
) -> str:
    """Convert wikilinks on a non-fenced line while skipping inline code spans."""
    parts = re.split(r"(`[^`\n]+`)", line)
    for idx in range(0, len(parts), 2):
        parts[idx] = re.sub(
            r"\[\[([^\]]+)\]\]",
            lambda m: _convert_wikilink(m.group(1), current_rel, stem_map),
            parts[idx],
        )
    return "".join(parts)


def convert_note_to_github(
    text: str, current_rel: str, stem_map: dict[str, str]
) -> str:
    """Convert Obsidian wikilinks and callouts in `text` to GitHub Markdown."""
    out_lines: list[str] = []
    in_code = False

    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("```"):
            in_code = not in_code
            out_lines.append(line)
            continue
        if in_code:
            out_lines.append(line)
            continue

        callout_match = re.match(r"^(\s*>\s*)\[!([A-Za-z0-9_-]+)\]\s*(.*)$", line)
        if callout_match:
            prefix, raw_tag, title = callout_match.groups()
            gfm_tag = CALLOUT_MAP.get(raw_tag.lower(), "NOTE")
            out_lines.append(f"{prefix}[!{gfm_tag}]")
            title_clean = _convert_line_outside_inline_code(
                title.strip(), current_rel, stem_map
            )
            if title_clean:
                out_lines.append(f"{prefix}**{title_clean}**")
            continue

        out_lines.append(_convert_line_outside_inline_code(line, current_rel, stem_map))

    trailing_nl = "\n" if text.endswith("\n") else ""
    return "\n".join(out_lines) + trailing_nl


def export_vault(
    source_dir: pathlib.Path,
    dest_dir: pathlib.Path,
    skip_rel: frozenset[str] = frozenset({"Build_Log.md"}),
) -> list[str]:
    """Export Obsidian notes from `source_dir` to GitHub format in `dest_dir`."""
    source_dir = source_dir.resolve()
    dest_dir = dest_dir.resolve()
    stem_map = build_stem_map(source_dir)
    src_rels = set(stem_map.values())

    dest_dir.mkdir(parents=True, exist_ok=True)
    for existing in sorted(dest_dir.rglob("*.md")):
        rel = existing.relative_to(dest_dir).as_posix()
        if rel not in src_rels:
            existing.unlink()

    written: list[str] = []
    for rel, src_rel in sorted(
        (p.relative_to(source_dir).as_posix(), p) for p in source_dir.rglob("*.md")
    ):
        if rel in skip_rel:
            continue
        converted = convert_note_to_github(
            src_rel.read_text(encoding="utf-8"), rel, stem_map
        )
        out_path = dest_dir / rel
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(converted, encoding="utf-8")
        written.append(rel)
    return written


def main(argv: list[str] | None = None) -> int:
    """Parse CLI arguments and export an Obsidian vault to GitHub Markdown."""
    parser = argparse.ArgumentParser(
        description="Convert an Obsidian ESI vault into GitHub-native Markdown."
    )
    parser.add_argument("--source", type=pathlib.Path, required=True)
    parser.add_argument(
        "--dest",
        type=pathlib.Path,
        default=pathlib.Path(__file__).resolve().parent.parent
        / "ESI_Concours_AI_2026_Upgraded",
    )
    parser.add_argument(
        "--include-build-log",
        action="store_true",
        help="Also overwrite Build_Log.md from source (omit to preserve sanitized log).",
    )
    args = parser.parse_args(argv)
    skip = frozenset() if args.include_build_log else frozenset({"Build_Log.md"})
    written = export_vault(args.source, args.dest, skip_rel=skip)
    print(f"Exported {len(written)} GitHub-formatted notes to {args.dest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

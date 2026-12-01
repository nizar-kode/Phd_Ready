"""Shared Google Drive indexing and download helpers for Tresor CSE scripts."""

from __future__ import annotations

import logging
import pathlib
import re

import requests

HEADERS = {"User-Agent": "Mozilla/5.0"}
REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT_DIR = REPO_ROOT / "_sources"
GDRIVE_DIR = OUT_DIR / "gdrive"

logger = logging.getLogger(__name__)


def flatten_files(items: list[dict], prefix: str = "") -> list[tuple[str, str, str]]:
    """Flatten nested Google Drive folder/file JSON trees into (rel_path, file_id, url)."""
    out: list[tuple[str, str, str]] = []
    for item in items:
        item_type = item.get("type")
        if item_type == "file" and item.get("id"):
            out.append(
                (
                    f"{prefix}/{item['name']}".lstrip("/"),
                    item["id"],
                    item.get("url", ""),
                )
            )
        elif item_type == "folder":
            sub_prefix = f"{prefix}/{item['name']}".lstrip("/")
            out.extend(flatten_files(item.get("children", []), sub_prefix))
    return out


def download_gdrive_file(fid: str, dest: pathlib.Path, *, min_bytes: int = 500) -> bool:
    """Download a public Google Drive file by ID to `dest`, skipping valid cached files."""
    if dest.exists() and dest.stat().st_size > min_bytes:
        return True
    url = f"https://drive.google.com/uc?export=download&id={fid}"
    try:
        resp = requests.get(url, timeout=30, headers=HEADERS, allow_redirects=True)
        content_type = resp.headers.get("content-type", "").lower()
        if "text/html" in content_type and b"confirm=" in resp.content:
            match = re.search(rb"confirm=([0-9A-Za-z_-]+)", resp.content)
            if match:
                token = match.group(1).decode("ascii", errors="ignore")
                resp = requests.get(
                    f"{url}&confirm={token}", timeout=30, headers=HEADERS
                )
                content_type = resp.headers.get("content-type", "").lower()
        if (
            resp.status_code == 200
            and "text/html" not in content_type
            and len(resp.content) > min_bytes
        ):
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(resp.content)
            return True
        logger.warning(
            "Unexpected response for Google Drive file %s -> %s (status=%s, type=%s, size=%d)",
            fid,
            dest.name,
            resp.status_code,
            content_type,
            len(resp.content),
        )
    except (requests.RequestException, OSError) as exc:
        logger.warning(
            "Failed downloading Google Drive file %s -> %s: %s", fid, dest, exc
        )
    return False

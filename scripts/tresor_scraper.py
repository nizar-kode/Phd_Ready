"""Fast multithreaded Tresor CSE HTML/JSON + Google Drive resource scraper."""

from __future__ import annotations

import concurrent.futures
import json
import logging
import re
import socket

import bs4
import requests

try:
    from .gdrive_utils import (
        GDRIVE_DIR,
        HEADERS,
        OUT_DIR,
        download_gdrive_file,
        flatten_files,
    )
except ImportError:
    from gdrive_utils import (
        GDRIVE_DIR,
        HEADERS,
        OUT_DIR,
        download_gdrive_file,
        flatten_files,
    )

logger = logging.getLogger(__name__)

# DNS fallback for tresor.cse.club (resolved via 8.8.8.8 / 1.1.1.1 -> 168.119.149.59)
_ORIG_GETADDRINFO = socket.getaddrinfo
_TRESOR_HOSTS: set[str | bytes] = {
    "tresor.cse.club",
    "cse.club",
    b"tresor.cse.club",
    b"cse.club",
}


def _patched_getaddrinfo(
    host: str | bytes | None,
    port: str | int | None,
    *args: int,
    **kwargs: int,
) -> list:
    """Resolve tresor.cse.club via known public IP when local ISP DNS fails."""
    try:
        return _ORIG_GETADDRINFO(host, port, *args, **kwargs)
    except socket.gaierror:
        if host in _TRESOR_HOSTS:
            return _ORIG_GETADDRINFO("168.119.149.59", port, *args, **kwargs)
        raise


def install_dns_fallback() -> None:
    """Install the socket DNS fallback for tresor.cse.club if not already active."""
    if socket.getaddrinfo is not _patched_getaddrinfo:
        socket.getaddrinfo = _patched_getaddrinfo


def fetch_tresor_index() -> dict:
    """Fetch and persist Next.js `__NEXT_DATA__` pageProps JSON from tresor.cse.club."""
    install_dns_fallback()
    GDRIVE_DIR.mkdir(parents=True, exist_ok=True)
    resp = requests.get("https://tresor.cse.club/", timeout=20, headers=HEADERS)
    resp.encoding = "utf-8"
    resp.raise_for_status()
    soup = bs4.BeautifulSoup(resp.text, "lxml")
    nd = soup.find("script", id="__NEXT_DATA__")
    if not nd or not nd.string:
        raise RuntimeError("Missing __NEXT_DATA__ on tresor.cse.club")
    data = json.loads(nd.string)
    pp = data["props"]["pageProps"]
    (OUT_DIR / "tresor_pageProps.json").write_text(
        json.dumps(pp, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    return pp


def folder_id(url: str | None) -> str | None:
    """Extract the Google Drive folder ID from a Drive folder URL."""
    if not url:
        return None
    match = re.search(r"/folders/([A-Za-z0-9_-]+)", url)
    return match.group(1) if match else None


def list_gdrive_folder(fid: str, depth: int = 0, max_depth: int = 2) -> list[dict]:
    """Recursively list public Google Drive folder entries up to `max_depth`."""
    url = f"https://drive.google.com/embeddedfolderview?id={fid}#list"
    try:
        resp = requests.get(url, timeout=15, headers=HEADERS)
        if resp.status_code != 200:
            logger.warning(
                "Non-200 status %s listing GDrive folder %s", resp.status_code, fid
            )
            return []
    except requests.RequestException as exc:
        logger.warning("Network error listing GDrive folder %s: %s", fid, exc)
        return [{"type": "error", "name": str(exc)}]

    soup = bs4.BeautifulSoup(resp.text, "lxml")
    entries: list[dict] = []
    subfolders: list[dict] = []
    for row in soup.select("div.flip-entry"):
        anchor = row.find("a", href=True)
        if not anchor:
            continue
        href = anchor["href"]
        title_el = row.select_one(".flip-entry-title")
        name = (
            title_el.get_text(" ", strip=True)
            if title_el
            else anchor.get_text(" ", strip=True)
        )
        if "/folders/" in href:
            sub_id = folder_id(href)
            item = {
                "type": "folder",
                "name": name,
                "id": sub_id,
                "url": href,
                "children": [],
            }
            entries.append(item)
            if sub_id and depth < max_depth:
                subfolders.append(item)
        else:
            match = re.search(r"/d/([A-Za-z0-9_-]+)", href) or re.search(
                r"id=([A-Za-z0-9_-]+)", href
            )
            entries.append(
                {
                    "type": "file",
                    "name": name,
                    "id": match.group(1) if match else "",
                    "url": href,
                }
            )

    if subfolders:
        with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
            futs = {
                ex.submit(list_gdrive_folder, it["id"], depth + 1, max_depth): it
                for it in subfolders
            }
            for fut in concurrent.futures.as_completed(futs):
                futs[fut]["children"] = fut.result()
    return entries


def collect_target_modules(pp: dict) -> dict[str, dict[str, str]]:
    """Collect target ESI 1CS/2CS/3CS module resource dictionaries from Tresor pageProps."""
    targets: dict[str, dict[str, str]] = {}
    for mod in pp["_1cs"]["firstSemestre"]["modules"]:
        if any(
            mod["name"].startswith(prefix) for prefix in ("RO -", "THP -", "ANUM -")
        ):
            targets["1CS_" + mod["name"].split(" ")[0]] = mod["resources"]
    for sem_k in ("firstSemestre", "secondSemestre"):
        for mod in pp["_2cs"]["SID"][sem_k]["modules"]:
            code = mod["name"].split(" ")[0].strip()
            if code in {"ML", "ANAD", "CRP", "MASD", "TOAI", "RCR"}:
                targets["2CS_SID_" + code] = mod["resources"]
    for sem_k in ("firstSemestre", "secondSemestre"):
        for mod in pp["_2cs"]["SIQ"][sem_k]["modules"]:
            code = mod["name"].split(" ")[0].strip()
            if code in {"TPGO", "OPTM"}:
                targets["2CS_SIQ_" + code] = mod["resources"]
    for mod in pp["_3csMaster"]["modules"]:
        if (
            mod.get("name") in {"Intelligence Artificielle", "Machine Learning"}
            and "resources" in mod
        ):
            targets["3CS_" + mod["name"].replace(" ", "_")] = mod["resources"]
    return targets


def main() -> None:
    """Crawl target Tresor CSE Google Drive trees and download PDFs."""
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    install_dns_fallback()
    GDRIVE_DIR.mkdir(parents=True, exist_ok=True)
    pp_path = OUT_DIR / "tresor_pageProps.json"
    pp = (
        json.loads(pp_path.read_text(encoding="utf-8"))
        if pp_path.exists()
        else fetch_tresor_index()
    )
    targets = collect_target_modules(pp)
    print(f"Crawling {len(targets)} target modules...", flush=True)

    tasks = []
    tree: dict[str, dict[str, list]] = {k: {} for k in targets}
    with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
        for mod, res in targets.items():
            for cat, url in res.items():
                fid = folder_id(url)
                if fid:
                    fut = ex.submit(list_gdrive_folder, fid, 0, 2)
                    tasks.append((fut, mod, cat))
        for fut, mod, cat in tasks:
            tree[mod][cat] = fut.result()
            files = flatten_files(tree[mod][cat])
            print(f"  {mod}/{cat}: {len(files)} files", flush=True)

    (OUT_DIR / "gdrive_index.json").write_text(
        json.dumps(tree, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    to_dl = []
    target_mods = (
        "1CS_RO",
        "1CS_THP",
        "2CS_SID_ANAD",
        "2CS_SID_MASD",
        "2CS_SID_TOAI",
        "2CS_SID_RCR",
        "2CS_SIQ_OPTM",
        "3CS_Machine_Learning",
        "3CS_Intelligence_Artificielle",
    )
    for mod in target_mods:
        for cat in ("cours", "emd", "td"):
            for rel, fid, _ in flatten_files(tree.get(mod, {}).get(cat, [])):
                if not rel.lower().endswith(".pdf"):
                    continue
                safe_rel = re.sub(r'[<>:"|?*]', "_", rel)
                dest = GDRIVE_DIR / mod / cat / safe_rel
                to_dl.append((fid, dest, mod, cat, rel))

    print(f"Downloading up to {len(to_dl)} PDFs...", flush=True)
    ok = 0
    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as ex:
        futs = {
            ex.submit(download_gdrive_file, fid, dest): (mod, cat, rel)
            for fid, dest, mod, cat, rel in to_dl
        }
        for fut in concurrent.futures.as_completed(futs):
            if fut.result():
                ok += 1
    print(f"Downloaded/cached {ok}/{len(to_dl)} PDFs.", flush=True)


if __name__ == "__main__":
    main()

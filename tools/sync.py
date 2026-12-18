#!/usr/bin/env python3
"""Snapshot the Soniox "Voice AI Wiki" into this repository.

Fetches the concept graph and every concept page, converts the HTML to
plain text, and writes a MANIFEST.json pinning source, date and hashes.

Source: https://soniox.com/wiki
Graph:  https://soniox.com/wiki-graph.json
Pages:  https://soniox.com/wiki/<id>

Usage:
    python3 tools/sync.py            # fetch missing pages, refresh graph
    python3 tools/sync.py --force    # re-fetch all pages
    python3 tools/sync.py --dry-run  # show what would be fetched
"""

from __future__ import annotations

import argparse
import hashlib
import html
import json
import re
import sys
import time
import urllib.error
import urllib.request
from datetime import UTC, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
PAGES = DATA / "pages"

BASE = "https://soniox.com"
GRAPH_URL = f"{BASE}/wiki-graph.json"
PAGE_URL = BASE + "/wiki/{id}"
HEADERS = {"User-Agent": "voice-ai-wiki-snapshot/1.0 (+local research; contact: dsactivi@gmail.com)"}
DELAY_S = 0.4  # polite pause between page requests


def get(url: str, timeout: int = 30) -> bytes:
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def html_to_text(raw: str) -> str:
    """Minimal HTML -> Markdown-ish text, keeping headings and list items."""
    s = raw
    s = re.sub(r"<script.*?</script>", "", s, flags=re.DOTALL | re.IGNORECASE)
    s = re.sub(r"<style.*?</style>", "", s, flags=re.DOTALL | re.IGNORECASE)
    # Prefer <main> when present, else <article>, else body.
    for tag in ("main", "article"):
        m = re.search(rf"<{tag}[^>]*>(.*)</{tag}>", s, flags=re.DOTALL | re.IGNORECASE)
        if m:
            s = m.group(1)
            break
    # Headings
    for lvl in range(1, 4):
        s = re.sub(
            rf"<h{lvl}[^>]*>(.*?)</h{lvl}>",
            lambda m, lvl=lvl: "\n" + "#" * lvl + " " + re.sub(r"<[^>]+>", "", m.group(1)).strip() + "\n",
            s,
            flags=re.DOTALL | re.IGNORECASE,
        )
    s = re.sub(r"<li[^>]*>(.*?)</li>", lambda m: "- " + m.group(1).strip() + "\n", s, flags=re.DOTALL | re.IGNORECASE)
    s = re.sub(r"</(p|div|section|ul|ol|table|tr)>", "\n", s, flags=re.IGNORECASE)
    s = re.sub(r"<[^>]+>", " ", s)
    s = html.unescape(s)
    s = re.sub(r"[ \t]+", " ", s)
    s = re.sub(r"\n\s*\n\s*\n+", "\n\n", s)
    return s.strip()


def sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--force", action="store_true", help="re-fetch pages that already exist")
    ap.add_argument("--dry-run", action="store_true", help="only print what would happen")
    args = ap.parse_args()

    PAGES.mkdir(parents=True, exist_ok=True)

    print(f"fetch {GRAPH_URL}")
    if args.dry_run:
        graph_raw = None
    else:
        graph_raw = get(GRAPH_URL)
        (DATA / "wiki-graph.json").write_bytes(graph_raw)
    graph = json.loads(graph_raw) if graph_raw else json.loads((DATA / "wiki-graph.json").read_text())
    nodes = graph["nodes"]
    print(f"  nodes={len(nodes)} links={len(graph['links'])}")

    fetched_at = datetime.now(UTC).isoformat(timespec="seconds")
    manifest = {
        "source": {"graph": GRAPH_URL, "page_template": PAGE_URL, "wiki": f"{BASE}/wiki"},
        "fetched_at": fetched_at,
        "node_count": len(nodes),
        "link_count": len(graph["links"]),
        "pages": {},
    }

    ok = skipped = failed = 0
    for i, node in enumerate(nodes, 1):
        nid = node["id"]
        out = PAGES / f"{nid}.md"
        if out.exists() and not args.force:
            body = out.read_text(encoding="utf-8")
            manifest["pages"][nid] = {"path": f"pages/{nid}.md", "sha256": sha(body), "cached": True}
            skipped += 1
            continue
        if args.dry_run:
            print(f"  would fetch {nid}")
            continue
        url = PAGE_URL.format(id=nid)
        try:
            text = html_to_text(get(url).decode("utf-8", "replace"))
        except (urllib.error.URLError, TimeoutError) as e:  # network problems
            print(f"  FAIL {nid}: {e}", file=sys.stderr)
            failed += 1
            continue
        fm = (
            f"<!-- source: {url}\n"
            f"     title: {node.get('title','')}\n"
            f"     section: {node.get('section','')}\n"
            f"     fetched_at: {fetched_at} -->\n\n"
        )
        out.write_text(fm + text + "\n", encoding="utf-8")
        manifest["pages"][nid] = {"path": f"pages/{nid}.md", "sha256": sha(out.read_text(encoding="utf-8"))}
        ok += 1
        print(f"  [{i}/{len(nodes)}] {nid}")
        time.sleep(DELAY_S)

    if not args.dry_run:
        (DATA / "MANIFEST.json").write_text(
            json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
        )
    print(f"done: fetched={ok} skipped={skipped} failed={failed}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Query the local Voice AI Wiki snapshot (offline, no network).

Reads data/wiki-graph.json and data/pages/*.md produced by tools/sync.py.

Usage:
    python3 tools/voicewiki.py list [--section "Voice Agents"]
    python3 tools/voicewiki.py sections
    python3 tools/voicewiki.py show <id>
    python3 tools/voicewiki.py related <id>
    python3 tools/voicewiki.py search "<term>" [--limit 10]
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
GRAPH = DATA / "wiki-graph.json"
PAGES = DATA / "pages"


def load_graph() -> dict:
    if not GRAPH.exists():
        sys.exit("data/wiki-graph.json fehlt - zuerst: python3 tools/sync.py")
    return json.loads(GRAPH.read_text(encoding="utf-8"))


def nodes_by_id(g: dict) -> dict:
    return {n["id"]: n for n in g["nodes"]}


def neighbors(g: dict, nid: str) -> list[tuple[str, int]]:
    weights: dict[str, int] = {}
    for e in g["links"]:
        if e["source"] == nid:
            other = e["target"]
        elif e["target"] == nid:
            other = e["source"]
        else:
            continue
        weights[other] = weights.get(other, 0) + e.get("weight", 0)
    return sorted(weights.items(), key=lambda x: (-x[1], x[0]))


def page_text(nid: str) -> str:
    p = PAGES / f"{nid}.md"
    if not p.exists():
        sys.exit(f"Seite {nid} nicht im Snapshot - sync.py laufen lassen. Pfad: {p}")
    return p.read_text(encoding="utf-8")


def cmd_list(g: dict, args) -> None:
    nodes = g["nodes"]
    if args.section:
        want = args.section.lower()
        nodes = [n for n in nodes if want in n["section"].lower()]
    for n in sorted(nodes, key=lambda x: (-x["degree"], x["id"])):
        print(f"{n['degree']:2d}  {n['id']:<42} {n['title']:<40} [{n['section']}]")
    print(f"\n{len(nodes)} Konzepte")


def cmd_sections(g: dict, args) -> None:
    counts: dict[str, int] = {}
    for n in g["nodes"]:
        counts[n["section"]] = counts.get(n["section"], 0) + 1
    for sec, c in sorted(counts.items(), key=lambda x: -x[1]):
        print(f"{c:3d}  {sec}")


def cmd_show(g: dict, args) -> None:
    print(f"# {args.id}\n")
    print(page_text(args.id))


def cmd_related(g: dict, args) -> None:
    ids = nodes_by_id(g)
    if args.id not in ids:
        sys.exit(f"unbekannte id: {args.id}")
    print(f"Nachbarn von {args.id} ({ids[args.id]['title']}):")
    for nid, w in neighbors(g, args.id):
        n = ids.get(nid, {})
        print(f"  w={w:<3} {nid:<42} {n.get('title','')}")


def cmd_search(g: dict, args: dict) -> None:
    term = args.term.lower()
    hits = []
    for n in g["nodes"]:
        p = PAGES / f"{n['id']}.md"
        if not p.exists():
            continue
        for ln, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            if term in line.lower():
                hits.append((n["id"], n["title"], ln, line.strip()))
    for nid, title, ln, line in hits[: args.limit]:
        snippet = line[:160]
        print(f"{nid}:{ln}  {snippet}")
    print(f"\n{len(hits)} Treffer (angezeigt: {min(len(hits), args.limit)})")


def main() -> int:
    ap = argparse.ArgumentParser(description="Voice AI Wiki snapshot abfragen")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("list")
    p.add_argument("--section")
    p.set_defaults(fn=cmd_list)
    sub.add_parser("sections").set_defaults(fn=cmd_sections)
    p = sub.add_parser("show")
    p.add_argument("id")
    p.set_defaults(fn=cmd_show)
    p = sub.add_parser("related")
    p.add_argument("id")
    p.set_defaults(fn=cmd_related)
    p = sub.add_parser("search")
    p.add_argument("term")
    p.add_argument("--limit", type=int, default=10)
    p.set_defaults(fn=cmd_search)

    args = ap.parse_args()
    g = load_graph()
    args.fn(g, args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

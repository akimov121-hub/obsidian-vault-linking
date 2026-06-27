#!/usr/bin/env python3
"""
Wiki-link integrity checker for an Obsidian vault.

Usage:
    python check_wiki_links.py <path to vault root> [options]

Options:
    --hub-prefix PREFIX   Only count notes whose filename starts with PREFIX
                          as graph hubs in the backlinks report (e.g. "Note "
                          or "Описание "). Default: count every note.
    --orphans             Also list orphan notes (no incoming and no outgoing
                          wiki-links) — candidates to connect or archive.
    --json                Emit a machine-readable JSON report instead of text.

What it does:
    1. Finds every [[wiki-link]] in every .md file of the vault.
    2. Resolves each link against the actual files in the vault.
    3. Reports working vs broken links, the busiest hub notes (by incoming
       links), and optionally orphan notes.

Why this version is reliable:
    Fenced code blocks (``` ... ``` / ~~~ ... ~~~) and inline code spans
    (`...`) are STRIPPED before scanning. Obsidian never pulls links out of
    code into its graph, so a [[Example]] shown inside a documentation snippet
    is NOT a real link — and this checker no longer reports it as broken.
    Remaining "broken" links therefore point to genuinely missing targets
    (typos, deleted files, renames).
"""

import argparse
import json
import re
import sys
from pathlib import Path
from collections import Counter, defaultdict

# [[target]] or [[target|alias]] or [[target#heading]] — capture the target only.
WIKI_LINK = re.compile(r"\[\[([^\]\|#]+?)(?:#[^\]\|]*)?(?:\|[^\]]*)?\]\]")
FENCED_BLOCK = re.compile(r"(^|\n)[ \t]*(`{3,}|~{3,}).*?\n.*?\2", re.DOTALL)
INLINE_CODE = re.compile(r"`[^`\n]*`")


def strip_code(text: str) -> str:
    """Remove fenced blocks and inline code so their contents are not scanned."""
    text = FENCED_BLOCK.sub("\n", text)
    text = INLINE_CODE.sub(" ", text)
    return text


def is_hidden(path: Path, root: Path) -> bool:
    """Skip hidden dirs like .obsidian, .git, .trash, auto-memory dot-dirs."""
    return any(part.startswith(".") for part in path.relative_to(root).parts)


def build_index(root: Path) -> dict:
    """Index every file by lowercased basename and stem for link resolution."""
    idx: dict[str, list[Path]] = defaultdict(list)
    for p in root.rglob("*"):
        if p.is_file() and not is_hidden(p, root):
            idx[p.name.lower()].append(p)
            idx[p.stem.lower()].append(p)
    return idx


def collect_links(root: Path) -> list:
    """All wiki-links in all .md files, with code stripped first."""
    links: list[tuple[Path, str]] = []
    for md in root.rglob("*.md"):
        if is_hidden(md, root):
            continue
        try:
            text = strip_code(md.read_text(encoding="utf-8"))
        except Exception:
            continue
        for m in WIKI_LINK.finditer(text):
            target = m.group(1).strip()
            if target:
                links.append((md, target))
    return links


def main() -> int:
    ap = argparse.ArgumentParser(add_help=True, description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("root", help="path to the vault root")
    ap.add_argument("--hub-prefix", default=None,
                    help='only notes whose name starts with this prefix count as hubs')
    ap.add_argument("--orphans", action="store_true", help="also list orphan notes")
    ap.add_argument("--json", action="store_true", help="emit a JSON report")
    args = ap.parse_args()

    root = Path(args.root).expanduser().resolve()
    if not root.is_dir():
        print(f"Not a directory: {root}", file=sys.stderr)
        return 2

    index = build_index(root)
    links = collect_links(root)

    ok = 0
    broken: list[tuple[Path, str]] = []
    incoming: Counter[str] = Counter()
    has_outgoing: set[str] = set()

    for src, target in links:
        has_outgoing.add(src.stem)
        key = target.lower()
        if key in index:
            ok += 1
            for p in index[key]:
                if p.suffix.lower() != ".md" or p.name == src.name:
                    continue
                if args.hub_prefix and not p.stem.startswith(args.hub_prefix):
                    continue
                incoming[p.stem] += 1
        else:
            broken.append((src, target))

    orphans: list[str] = []
    if args.orphans:
        for md in root.rglob("*.md"):
            if is_hidden(md, root):
                continue
            stem = md.stem
            if stem.startswith("_"):  # skip index/MOC files like _Index
                continue
            if incoming.get(stem, 0) == 0 and stem not in has_outgoing:
                orphans.append(str(md.relative_to(root)))

    if args.json:
        print(json.dumps({
            "vault": str(root),
            "working_links": ok,
            "broken_links": [{"source": str(s.relative_to(root)), "target": t} for s, t in broken],
            "hubs": incoming.most_common(),
            "orphans": orphans,
        }, ensure_ascii=False, indent=2))
        return 0 if not broken else 1

    print(f"Vault: {root}\n")
    print(f"Working wiki-links: {ok}")
    print(f"Broken links: {len(broken)}\n")

    if broken:
        print("Broken (target not found in vault):")
        for src, target in broken:
            print(f"  ❌ {src.relative_to(root)} → [[{target}]]")
        print("\nThese are real misses — code examples were already excluded.")
        print("Fix with an Edit in the source file (typo / renamed / deleted target).\n")

    if incoming:
        label = f' (prefix "{args.hub_prefix}")' if args.hub_prefix else ""
        print(f"Top hub notes by incoming links{label}:")
        for name, count in incoming.most_common(10):
            print(f"  {count:>3d}  {name}")
        print()

    if args.orphans:
        if orphans:
            print("Orphan notes (no incoming and no outgoing links):")
            for o in orphans:
                print(f"  • {o}")
        else:
            print("No orphan notes — every note is connected.")

    return 0 if not broken else 1


if __name__ == "__main__":
    sys.exit(main())

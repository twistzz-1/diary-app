#!/usr/bin/env python3
"""Simple electronic diary with read and archive features."""

from __future__ import annotations

import argparse
import datetime as dt
import json
from pathlib import Path

BASE_DIR = Path(__file__).parent
DATA_FILE = BASE_DIR / "diary_entries.json"
ARCHIVE_FILE = BASE_DIR / "diary_archive.json"


def _load_entries(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def _save_entries(path: Path, entries: list[dict[str, str]]) -> None:
    with path.open("w", encoding="utf-8") as f:
        json.dump(entries, f, ensure_ascii=False, indent=2)


def add_entry(content: str) -> dict[str, str]:
    entries = _load_entries(DATA_FILE)
    entry = {
        "id": str(len(entries) + 1),
        "date": dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "content": content.strip(),
    }
    entries.append(entry)
    _save_entries(DATA_FILE, entries)
    return entry


def read_entries(show_archive: bool = False) -> list[dict[str, str]]:
    path = ARCHIVE_FILE if show_archive else DATA_FILE
    return _load_entries(path)


def archive_entries() -> int:
    entries = _load_entries(DATA_FILE)
    if not entries:
        return 0

    archive = _load_entries(ARCHIVE_FILE)
    archive.extend(entries)
    _save_entries(ARCHIVE_FILE, archive)
    _save_entries(DATA_FILE, [])
    return len(entries)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Electronic diary")
    sub = parser.add_subparsers(dest="command", required=True)

    add_p = sub.add_parser("add", help="Add a new diary entry")
    add_p.add_argument("content", help="Diary content")

    sub.add_parser("read", help="Read active diary entries")
    sub.add_parser("read-archive", help="Read archived diary entries")
    sub.add_parser("archive", help="Move active entries into archive")

    return parser


def format_entries(entries: list[dict[str, str]]) -> str:
    if not entries:
        return "No entries found."
    blocks = []
    for item in entries:
        blocks.append(f"[{item['id']}] {item['date']}\n{item['content']}")
    return "\n\n".join(blocks)


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "add":
        entry = add_entry(args.content)
        print(f"Added entry #{entry['id']}")
    elif args.command == "read":
        print(format_entries(read_entries(False)))
    elif args.command == "read-archive":
        print(format_entries(read_entries(True)))
    elif args.command == "archive":
        moved = archive_entries()
        print(f"Archived {moved} entries.")


if __name__ == "__main__":
    main()

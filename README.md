# Electronic Diary / 电子日记本

A simple command-line electronic diary with reading and archiving functions.

## Features

- Add diary entries
- Read current entries
- Archive current entries
- Read archived entries

## Usage

```bash
python3 diary.py add "Today I learned something new."
python3 diary.py read
python3 diary.py archive
python3 diary.py read-archive
```

Data is stored in:

- `diary_entries.json` (current entries)
- `diary_archive.json` (archived entries)

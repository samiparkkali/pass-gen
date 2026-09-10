# PassGen

A small Tkinter desktop app that generates strong random passwords and keeps
a local, gitignored lookup of website/email/password entries.

## Features

- One-click random password (letters + symbols + digits), copied straight to
  the clipboard
- Save an entry per website to `data.json` (kept out of git)
- Look up a saved entry by website name

## Setup

```bash
pip install pyperclip
python main.py
```

## Note

`data.json` is where your saved credentials live locally — it's gitignored
on purpose. Don't remove that ignore rule.

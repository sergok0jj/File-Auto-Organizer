# File Auto-Organizer

Python script that watches a folder and automatically sorts files by type every 10 minutes.

## Stack
- Python 3.x
- `os`, `shutil` — built-in
- `watchdog` — real-time folder monitoring
- `schedule` — periodic runs

## Categories
| Folder | Extensions |
|--------|-----------|
| Documents | .pdf .docx .txt .pptx |
| Images | .jpg .png .gif .webp |
| Music | .mp3 .wav .flac |
| Video | .mp4 .mov .avi |
| Archives | .zip .rar .tar .gz |
| Code | .py .js .html .css .json |
| Sheets | .xlsx .csv |
| Other | everything else |

## Install

```bash
pip install -r requirements.txt
```

## Run

```bash
python organizer.py
```

By default watches `~/Downloads`. Change `FOLDER` in the script to any path.

## How it works
1. Organizes existing files on launch
2. Watches for new files via `watchdog`
3. Re-runs every 10 min via `schedule`
4. Stops cleanly with `Ctrl+C`

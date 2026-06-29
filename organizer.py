import os
import shutil
import schedule
import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

FOLDER = os.path.expanduser("~/Downloads")

CATEGORIES = {
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".pptx", ".xlsx"],
    "Images":    [".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg"],
    "Music":     [".mp3", ".wav", ".flac", ".aac"],
    "Video":     [".mp4", ".mov", ".avi", ".mkv"],
    "Archives":  [".zip", ".rar", ".tar", ".gz", ".7z"],
    "Code":      [".py", ".js", ".ts", ".html", ".css", ".json", ".sh"],
    "Sheets":    [".xlsx", ".csv", ".xls"],
}

def detect_category(filename):
    ext = os.path.splitext(filename)[1].lower()
    for category, extensions in CATEGORIES.items():
        if ext in extensions:
            return category
    return "Other"

def move_file(filepath):
    filename = os.path.basename(filepath)
    if filename.startswith(".") or os.path.isdir(filepath):
        return

    category = detect_category(filename)
    dest_folder = os.path.join(FOLDER, category)
    os.makedirs(dest_folder, exist_ok=True)

    dest = os.path.join(dest_folder, filename)
    if not os.path.exists(dest):
        shutil.move(filepath, dest)
        print(f"Moved: {filename} → {category}/")

def organize_folder():
    print("Organizing...")
    for filename in os.listdir(FOLDER):
        filepath = os.path.join(FOLDER, filename)
        move_file(filepath)
    print("Done.")

class FolderHandler(FileSystemEventHandler):
    def on_created(self, event):
        if not event.is_directory:
            move_file(event.src_path)

if __name__ == "__main__":
    organize_folder()

    schedule.every(10).minutes.do(organize_folder)

    observer = Observer()
    observer.schedule(FolderHandler(), FOLDER, recursive=False)
    observer.start()

    print(f"Watching: {FOLDER}")
    try:
        while True:
            schedule.run_pending()
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()

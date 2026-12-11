import os
import shutil
import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

# ===== SETTINGS =====
FOLDER_A = r"C:\path\to\FolderA"   # folder to watch (files are picked up from here)
FOLDER_B = r"C:\path\to\FolderB"   # sorted category folders are created here

# Folder name -> list of extensions
FILE_TYPES = {
    "Excel":      [".xlsx", ".xls", ".xlsm", ".csv"],
    "Word":       [".docx", ".doc"],
    "PowerPoint": [".pptx", ".ppt"],
    "PowerBI":    [".pbix", ".pbit"],
    "Tableau":    [".twb", ".twbx", ".tds", ".tdsx", ".hyper"],
    "Python":     [".py", ".pyw"],
    "Jupyter":    [".ipynb"],
    "Zip":        [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Database":   [".sql", ".db", ".sqlite", ".sqlite3", ".mdb", ".accdb", ".dump", ".backup", ".bak"],
    "Text":       [".txt"],
    "PDF":        [".pdf"],
    "Images":     [".jpg", ".jpeg", ".png", ".gif"],
}

# Any extension not listed above goes into this folder
OTHER_FOLDER = "Other"
# ====================

os.makedirs(FOLDER_A, exist_ok=True)
os.makedirs(FOLDER_B, exist_ok=True)


def get_category(ext):
    for folder, exts in FILE_TYPES.items():
        if ext in exts:
            return folder
    return OTHER_FOLDER


def move_file(path):
    if not os.path.isfile(path):
        return

    filename = os.path.basename(path)
    base, ext = os.path.splitext(filename)
    ext = ext.lower()

    # Skip temp files and unfinished downloads
    if filename.startswith("~$") or ext in (".tmp", ".crdownload", ".part"):
        return

    # Create the category folder based on file type
    category = get_category(ext)
    target_dir = os.path.join(FOLDER_B, category)
    os.makedirs(target_dir, exist_ok=True)

    # If a file with the same name exists, add a number
    target = os.path.join(target_dir, filename)
    counter = 1
    while os.path.exists(target):
        target = os.path.join(target_dir, f"{base}_{counter}{ext}")
        counter += 1

    time.sleep(1)  # wait for the file to finish saving
    try:
        shutil.move(path, target)
        print(f"Moved: {filename}  ->  {category}")
    except Exception as e:
        print(f"Error: {filename} -> {e}")


class Handler(FileSystemEventHandler):
    def on_created(self, event):
        if not event.is_directory:
            move_file(event.src_path)

    def on_moved(self, event):
        if not event.is_directory:
            move_file(event.dest_path)


if __name__ == "__main__":
    # Organize files that are already in the folder
    for f in os.listdir(FOLDER_A):
        move_file(os.path.join(FOLDER_A, f))

    observer = Observer()
    observer.schedule(Handler(), FOLDER_A, recursive=False)
    observer.start()
    print(f"Watching: {FOLDER_A}")
    print("Press Ctrl+C to stop")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()

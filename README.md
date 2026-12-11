# File-_-Organizer-Bot-
# File Organizer Bot

A Python bot that watches a folder in real time and automatically moves new files into sorted subfolders based on their type. Built with the `watchdog` library.

Drop a file into the watched folder (Folder A) and the bot instantly moves it to the right category folder inside the destination (Folder B).

## Features

- Real-time monitoring of a folder (`on_created` and `on_moved` events)
- Sorts files into 12 categories plus an `Other` folder for unknown types
- Never overwrites: if a file with the same name exists, it saves as `name_1.ext`, `name_2.ext`, and so on
- Skips temp and half-downloaded files (`~$*`, `.tmp`, `.crdownload`, `.part`)
- Organizes files that were already sitting in the folder when the bot starts
- Category folders are created automatically

## Categories

| Folder | Extensions |
|---|---|
| Excel | `.xlsx` `.xls` `.xlsm` `.csv` |
| Word | `.docx` `.doc` |
| PowerPoint | `.pptx` `.ppt` |
| PowerBI | `.pbix` `.pbit` |
| Tableau | `.twb` `.twbx` `.tds` `.tdsx` `.hyper` |
| Python | `.py` `.pyw` |
| Jupyter | `.ipynb` |
| Zip | `.zip` `.rar` `.7z` `.tar` `.gz` |
| Database | `.sql` `.db` `.sqlite` `.sqlite3` `.mdb` `.accdb` `.dump` `.backup` `.bak` |
| Text | `.txt` |
| PDF | `.pdf` |
| Images | `.jpg` `.jpeg` `.png` `.gif` |
| Other | everything else |

## Requirements

- Python 3.8 or newer
- [watchdog](https://pypi.org/project/watchdog/)

## Setup

```bash
git clone https://github.com/YOUR_USERNAME/file-organizer-bot.git
cd file-organizer-bot
pip install -r requirements.txt
```

## Configuration

Open `file_organizer.py` and set your two folders at the top:

```python
FOLDER_A = r"C:\path\to\FolderA"   # folder to watch
FOLDER_B = r"C:\path\to\FolderB"   # sorted folders are created here
```

To add or change categories, edit the `FILE_TYPES` dictionary.

## Usage

```bash
python file_organizer.py
```

The bot first organizes any files already in Folder A, then keeps watching for new ones. Press `Ctrl+C` to stop.

Example output:

```
Watching: C:\path\to\FolderA
Moved: report.xlsx  ->  Excel
Moved: notes.docx  ->  Word
```

### Run automatically at startup (Windows)

1. Rename `file_organizer.py` to `file_organizer.pyw` so no console window opens
2. Press `Win + R`, type `shell:startup`, and press Enter
3. Put a shortcut to the `.pyw` file in that folder

## Tech stack

Python, watchdog, os, shutil

## Roadmap

- [ ] Date-wise sorting (for example `Excel/2026-12/`)
- [ ] Logging to a file
- [ ] Retry when a large file is still being written

## License 
MIT

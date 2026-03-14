# Archiva

Archiva is a simple and efficient Python tool designed to scan directories and organize images, videos, and audio files into categorized folders automatically.

## 🚀 Features

- **Recursive Scan:** Finds files even inside subfolders.
- **GUI Selection:** Uses native file dialogs to select folders comfortably.
- **Customizable:** Control which files are moved via a JSON configuration.
- **Safe Copy:** Copies files to a new destination without modifying the original source.

## 🛠️ Requirements

- Python 3.x
- `tkinter` (usually included with standard Python installations)

## 📂 Configuration (Manual)

The script relies on an `extensions.json` file to identify and categorize file types.

**Note:** Currently, if you want to add more file extensions or new categories (e.g., .pdf, .docx), you must **manually edit** the `extensions.json` file.

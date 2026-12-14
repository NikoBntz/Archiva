# Imports
import json
import sys
import shutil
from pathlib import Path


# Functions
def extract_category_and_ext(array):
    categories = []
    extensions = []
    for category, ext in array.items():
        categories.append(category)
        extensions.append(ext)
    return categories, extensions


#! Main
source_path = Path(input("Write Source Directory: "))
if not source_path.is_dir():
    print("No valid directory")
    sys.exit(1)

destination_path = Path(input("Select Destination Directory: "))
if not destination_path.is_dir():
    print("No valid directory")
    sys.exit(1)

BASE_DIR = Path(__file__).resolve().parent
with open(BASE_DIR / "extensions.json", "r") as f:
    config = json.load(f)
types, extensions = extract_category_and_ext(config)

errors = 0

# Scan for files
for file in source_path.rglob("*"):
    if file.is_file():
        suffix = file.suffix.lower()


# # Check if files were found
# total_files = len(images_found) + len(videos_found) + len(audio_found)

# if total_files > 0:
#     print(
#         f"Found: {len(images_found)} images, {len(videos_found)} videos, and {len(audio_found)} audio files."
#     )
#     ask = input("Do you want to copy everything? (y/n): ")

#     if ask.lower() == "y":
#         print("Copying files...")
#         try:
#             (destination_path / "Images").mkdir(parents=True, exist_ok=True)
#             (destination_path / "Videos").mkdir(parents=True, exist_ok=True)
#             (destination_path / "Audio").mkdir(parents=True, exist_ok=True)
#         except Exception as e:
#             print(f"Error creating folders: {e}")
#             exit()

#         # Mapping files to their target folders
#         jobs = {
#             "images": (images_found, destination_path / "Images"),
#             "videos": (videos_found, destination_path / "Videos"),
#             "audio": (audio_found, destination_path / "Audio"),
#         }

#         for file_list, target_folder in jobs.values():
#             for file in file_list:
#                 try:
#                     shutil.copy(file, target_folder)
#                 except Exception as e:
#                     errors += 1
#                     print(f"Could not copy {file.name}: {e}")

#         print("Task finished successfully")
#         if errors > 0:
#             print(f"Total errors: {errors}")
#     else:
#         print("Operation cancelled")
# else:
#     print("No media files found")

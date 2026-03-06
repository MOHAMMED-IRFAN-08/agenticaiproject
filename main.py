import os
from agents import organize_files

folder_path = input("Enter folder path: ").strip()

if os.path.exists(folder_path):
    organize_files(folder_path)
else:
    print("Folder path not found.")
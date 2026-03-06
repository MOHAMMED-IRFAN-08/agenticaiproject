import os
import shutil
def organize_files(folder_path):
    categories = {
        "Images": [".jpg", ".png", ".jpeg"],
        "Documents": [".pdf", ".docx", ".txt"],
        "Videos": [".mp4", ".mkv"],
        "Music": [".mp3"]
    }
    for file in os.listdir(folder_path):
        file_path = os.path.join(folder_path, file)

        if os.path.isfile(file_path):

            for category, extensions in categories.items():

                if file.endswith(tuple(extensions)):

                    category_folder = os.path.join(folder_path, category)

                    os.makedirs(category_folder, exist_ok=True)

                    shutil.move(file_path, os.path.join(category_folder, file))

                    print(f"Moved {file} → {category}")
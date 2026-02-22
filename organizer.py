import os
import shutil

source_folder = "test_folder"

file_types = {
    "Images": [".png", ".jpg", ".jpeg"],
    "Documents": [".pdf", ".docx", ".txt"],
    "Videos": [".mp4", ".mkv"]
}

for filename in os.listdir(source_folder):
    file_path = os.path.join(source_folder, filename)

    if os.path.isfile(file_path):
        for folder, extensions in file_types.items():
            if any(filename.endswith(ext) for ext in extensions):
                target_folder = os.path.join(source_folder, folder)

                if not os.path.exists(target_folder):
                    os.makedirs(target_folder)

                shutil.move(file_path, os.path.join(target_folder, filename))
                print(f"Moved {filename} to {folder}")

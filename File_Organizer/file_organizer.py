import os
import shutil

# Folder path (change this to your folder)
FOLDER_PATH = input("Enter folder path to organize: ")

# File type categories
FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx"],
    "Videos": [".mp4", ".mkv", ".mov"],
    "Audio": [".mp3", ".wav"],
    "Archives": [".zip", ".rar"],
}

def create_folder(path):
    if not os.path.exists(path):
        os.makedirs(path)

def organize_files():
    if not os.path.exists(FOLDER_PATH):
        print("Folder not found!")
        return

    files = os.listdir(FOLDER_PATH)

    for file in files:
        file_path = os.path.join(FOLDER_PATH, file)

        if os.path.isdir(file_path):
            continue

        moved = False

        for folder, extensions in FILE_TYPES.items():
            if file.lower().endswith(tuple(extensions)):
                folder_path = os.path.join(FOLDER_PATH, folder)
                create_folder(folder_path)

                shutil.move(file_path, os.path.join(folder_path, file))
                print(f"Moved: {file} → {folder}")
                moved = True
                break

        if not moved:
            other_path = os.path.join(FOLDER_PATH, "Others")
            create_folder(other_path)
            shutil.move(file_path, os.path.join(other_path, file))
            print(f"Moved: {file} → Others")


organize_files()
print("File Organization Completed!")
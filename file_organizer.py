import os
import shutil

def organize_files(directory_path):
    # Dictionary mapping extensions to folder names
    formats = {
        "Images": [".jpg", ".jpeg", ".png", ".gif"],
        "Documents": [".pdf", ".docx", ".txt", ".xlsx"],
        "Videos": [".mp4", ".mkv"],
        "Zipped": [".zip", ".rar"]
    }

    if not os.path.exists(directory_path):
        print("Directory does not exist!")
        return

    for filename in os.listdir(directory_path):
        filepath = os.path.join(directory_path, filename)
        
        # Skip directories
        if os.path.isdir(filepath):
            continue

        # Check extension and move
        extension = os.path.splitext(filename)[1].lower()
        moved = False
        
        for folder, exts in formats.items():
            if extension in exts:
                target_folder = os.path.join(directory_path, folder)
                os.makedirs(target_folder, exist_ok=True)
                shutil.move(filepath, os.path.join(target_folder, filename))
                print(f"Moved {filename} to {folder}")
                moved = True
                break
        
        if not moved:
            print(f"Skipped {filename} (Unknown format)")

if __name__ == "__main__":
    path = input("Enter the full path of the folder to organize: ")
    organize_files(path)
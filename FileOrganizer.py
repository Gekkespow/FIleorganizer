import os
import shutil


path = r"C:\Users\hicha\Desktop"

file_types = {
    "images": [".jpg", "jpeg", ".png", ".gif", ".bmp"],
    "documents": [".pdf", ".docx", ".txt", ".xlsx", ".pptx"],
    "videos": [".mp4", ".mov", ".avi", ".mkv"],
    "music": [".mp3", ".wav", ".aac", ".flac"],
    "archives": [".zip", ".rar", ".tar", ".gz"],
    'scripts': [".py", ".js", ".sh", ".html", ".css"]
}

print("📂 File Organizer is running...")

for file in os.listdir(path):
    file_path = os.path.join(path, file)

    if os.path.isfile(file_path):
        file_ext = os.path.splitext(file)[1].lower()

        moved = False
        for folder, extensions in file_types.items():
            if file_ext in extensions:
                folder_path = os.path.join(path, folder)
                os.makedirs(folder_path, exist_ok=True)  # create if missing
                shutil.move(file_path, os.path.join(folder_path, file))
                print(f"Moved {file} to {folder}")
                moved = True
                break
        
        if not moved:
            other_folder = os.path.join(path, "Others")
            os.makedirs(other_folder, exist_ok=True)
            shutil.move(file_path, os.path.join(other_folder, file))
            print(f"Moved {file} to Others")

print("✅ All files organized successfully!")
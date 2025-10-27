import os
import shutil


path = r"C:\Users\hicha\Desktop"

file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".heic", ".webp"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv", ".flv", ".wmv", ".webm"],
    "Audio": [".mp3", ".wav", ".aac", ".flac", ".ogg", ".m4a"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".rtf", ".odt", ".tex"],
    "Spreadsheets": [".xls", ".xlsx", ".csv", ".ods"],
    "Presentations": [".ppt", ".pptx", ".key"],
    "Design_Files": [".psd", ".ai", ".xd", ".fig", ".sketch"],
    "Code": [".py", ".js", ".html", ".css", ".jsx", ".tsx", ".java", ".c", ".cpp", ".cs",
        ".php", ".rb", ".swift", ".go", ".sql", ".json", ".xml", ".yml", ".yaml"],
    "Scripts": [".sh", ".bat", ".ps1"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz", ".bz2"],
    "Applications": [".exe", ".msi"],
    "Game_Shortcuts": [".lnk", ".url"],
    "Game_Files": [".sav", ".pak", ".mod", ".rom", ".iso", ".bin"],
    "3D_Models": [".obj", ".fbx", ".stl", ".blend", ".dae", ".3ds"],
    "System": [".ini", ".cfg", ".log", ".tmp", ".dll", ".sys"],
    "Installers": [".msix", ".msixbundle", ".deb", ".pkg", ".dmg"],
    "Disk_Images": [".iso", ".vdi", ".vmdk", ".img"],
    "Other": []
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
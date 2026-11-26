import os
import shutil

def organize_files(target_directory):
    if not os.path.exists(target_directory):
        print(f"Error: Directory '{target_directory}' nahi mili!")
        return
    extensions_map = {
        'Images': ['.jpg', '.jpeg', '.png', '.gif'],
        'Documents': ['.pdf', '.docx', '.txt', '.csv', '.xlsx'],
        'Python_Files': ['.py'],
        'Archives': ['.zip', '.rar']
    }

    print(f"\nOrganizing files in: {target_directory}")
    print("=" * 50)

    file_count = 0
    for filename in os.listdir(target_directory):
        file_path = os.path.join(target_directory, filename)

        if os.path.isdir(file_path):
            continue
        _, ext = os.path.splitext(filename)
        ext = ext.lower()

        moved = False
        for category, extensions in extensions_map.items():
            if ext in extensions:
                category_folder = os.path.join(target_directory, category)
                os.makedirs(category_folder, exist_ok=True)
                
                target_path = os.path.join(category_folder, filename)
                shutil.move(file_path, target_path)
                print(f"Moved: {filename} ---> {category}/")
                file_count += 1
                moved = True
                break

    print("=" * 50)
    print(f"Task Complete! Total {file_count} files organized successfully.")

if __name__ == "__main__":
    target_folder = r"C:\Users\HP\Documents"
    organize_files(target_folder)
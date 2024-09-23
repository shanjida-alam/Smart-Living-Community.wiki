import os
from datetime import datetime

# Set the path to your image folder
folder_path = r'E:\Git-wiki-practise\Smart-Living-Community.wiki\images\dokka-setup'

# Get the list of all files in the folder
files = [f for f in os.listdir(folder_path) if f.lower().endswith('.png')]

# Sort files by modification date
files.sort(key=lambda f: os.path.getmtime(os.path.join(folder_path, f)))

# Rename the files
for i, file in enumerate(files):
    new_name = f"{i + 1}.jpg"
    old_file = os.path.join(folder_path, file)
    new_file = os.path.join(folder_path, new_name)
    os.rename(old_file, new_file)

print(f"Renamed {len(files)} files successfully.")

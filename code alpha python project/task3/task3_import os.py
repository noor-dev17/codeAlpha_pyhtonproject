import os
import shutil

# Source and Destination Folders

source_folder = "MyPhotos"
destination_folder = "NewPhotos"

# Create destination folder if it does not exist

if not os.path.exists(destination_folder):
    os.makedirs(destination_folder)

# Read all files from source folder

files = os.listdir(source_folder)

for file in files:

    if file.lower().endswith(".jpg"):

        source_path = os.path.join(source_folder, file)

        destination_path = os.path.join(
            destination_folder, file
        )

        shutil.move(source_path, destination_path)

        print(file, "Moved Successfully!")

print("\nAll JPG files have been moved!")
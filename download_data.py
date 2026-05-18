import kagglehub
import shutil
import os

print("Downloading dataset...")
# Download latest version
path = kagglehub.dataset_download("tmdb/tmdb-movie-metadata")

print("Path to dataset files:", path)

# Copy files to current directory
for file in os.listdir(path):
    if file.endswith('.csv'):
        shutil.copy(os.path.join(path, file), file)
        print(f"Copied {file} to current directory")

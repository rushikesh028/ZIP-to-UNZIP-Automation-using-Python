
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

# Project paths
BASE_DIR = Path(__file__).parent
ZIP_FOLDER = BASE_DIR / "zip_files"

# Create sample folder
sample_folder = ZIP_FOLDER / "sample_documents"
sample_folder.mkdir(parents=True, exist_ok=True)

# Create sample text files
(sample_folder / "notes.txt").write_text(
    "These are my Python automation notes.",
    encoding="utf-8"
)

(sample_folder / "readme.txt").write_text(
    "This ZIP file is created for testing ZIP automation.",
    encoding="utf-8"
)

# Create ZIP file
zip_path = ZIP_FOLDER / "sample_documents.zip"

with ZipFile(zip_path, "w", ZIP_DEFLATED) as zip_file:
    for file_path in sample_folder.iterdir():
        if file_path.is_file():
            zip_file.write(
                file_path,
                arcname=f"sample_documents/{file_path.name}"
            )

print("Sample ZIP file created successfully!")
print(f"ZIP location: {zip_path}")


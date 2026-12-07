# ZIP-to-UNZIP Automation using Python

A simple Python automation project that automatically detects ZIP files from a specified folder and extracts their contents into organized directories.

This project demonstrates how Python can automate repetitive file management tasks using built-in libraries.

## Project Overview

Manually extracting multiple ZIP files can be time-consuming. This automation script simplifies the process by scanning a folder for ZIP archives and extracting them automatically.

Each ZIP file is extracted into its own folder, keeping the extracted files organized and easy to access.

## Features

- Automatically detects ZIP files inside the input folder.
- Extracts ZIP archives into separate directories.
- Prevents duplicate extraction if the destination folder already exists.
- Validates extraction paths for security.
- Handles corrupted ZIP files and extraction errors.
- Maintains execution logs.
- Displays a summary of successful, failed, and skipped extractions.
- Includes a sample ZIP generator for testing.

## Technologies Used

- **Python 3**
- `pathlib` – File and directory path management.
- `zipfile` – ZIP archive handling and extraction.
- `logging` – Execution logs and error tracking.
- `shutil` – Directory cleanup operations.

## Project Structure

```text
zip_automation/
│
├── main.py
├── create_sample_zip.py
├── run_automation.bat
├── README.md
├── .gitignore
│
├── zip_files/
│   └── .gitkeep
│
└── extracted_files/
    └── .gitkeep
```

## How It Works

1. The script scans the `zip_files` directory.
2. It identifies ZIP files available for extraction.
3. It creates a separate destination folder for each ZIP archive.
4. It extracts the archive contents into the corresponding folder.
5. It skips archives that have already been extracted.
6. It handles errors and records execution details.
7. It displays a final execution summary.

## Installation and Usage

### 1. Clone the Repository

```bash
git clone https://github.com/rushikesh028/ZIP-to-UNZIP-Automation-using-Python.git
```

### 2. Navigate to the Project Directory

```bash
cd ZIP-to-UNZIP-Automation-using-Python
```

### 3. Generate Sample ZIP Files

```bash
python create_sample_zip.py
```

This creates a sample ZIP archive inside the `zip_files` directory.

### 4. Run the Automation

```bash
python main.py
```

Alternatively, on Windows, double-click:

```text
run_automation.bat
```

### 5. Check Extracted Files

After successful execution, extracted files will be available inside:

```text
extracted_files/
```

## Example

**Input:**

```text
zip_files/
└── sample_documents.zip
```

**Output:**

```text
extracted_files/
└── sample_documents/
    ├── notes.txt
    └── readme.txt
```

## Important Notes

- Place your ZIP archives inside the `zip_files` folder.
- Extracted content is stored inside `extracted_files`.
- Original ZIP archives are not deleted.
- Already-extracted archives are skipped.
- If you want to extract an updated ZIP with the same filename, remove its previous extraction folder first.

## Learning Outcomes

Through this project, I explored:

- Python file and folder automation.
- Working with ZIP archives.
- Using `pathlib` for filesystem operations.
- Exception handling and logging.
- Directory management.
- Basic file extraction security.
- Automating repetitive tasks using Python.

## Future Improvements

- Automatically monitor folders for newly added ZIP files.
- Support nested directories and multiple archive formats.
- Add a graphical user interface.
- Generate detailed extraction reports.
- Add configurable extraction destinations.

## Author

**Rushikesh Asawale**

- GitHub: [@rushikesh028](https://github.com/rushikesh028)
- LinkedIn: [Rushikesh Asawale](https://www.linkedin.com/in/rushikesh028)

---

*Built as a hands-on Python automation project to simplify everyday file management tasks.*

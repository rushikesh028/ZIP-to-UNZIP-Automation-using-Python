\# ZIP to UNZIP Automation using Python



\## Project Overview

A Python automation tool that extracts multiple ZIP files into separate folders automatically.



\## Technologies Used

\- Python

\- pathlib

\- zipfile

\- logging

\- shutil



\## Project Structure



```text

zip\_automation/

├── main.py

├── create\_sample\_zip.py

├── run\_automation.bat

├── README.md

├── .gitignore

├── zip\_files/

└── extracted\_files/

```



\## How to Use



1\. Download a ZIP file from any source.

2\. Copy it into the `zip\_files` folder.

3\. Open CMD inside the project directory.

4\. Execute:



```cmd

python main.py

```



5\. Find the extracted files inside `extracted\_files`.



Alternatively, double-click `run\_automation.bat`.



\## Features

\- Extracts multiple ZIP files.

\- Creates separate folders for each ZIP.

\- Skips previously extracted archives.

\- Handles corrupted ZIP files.

\- Prevents unsafe ZIP paths.

\- Displays extraction logs.



\## Project Objective

To automate repetitive ZIP extraction tasks and practise Python file handling, pathlib, ZIP operations, and exception handling.


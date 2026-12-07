
from pathlib import Path
from zipfile import ZipFile, BadZipFile
import logging
import shutil

# Define project paths
BASE_DIR = Path(__file__).parent

ZIP_FOLDER = BASE_DIR / "zip_files"
EXTRACT_FOLDER = BASE_DIR / "extracted_files"

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s"
)


def is_safe_path(destination, member_name):
    destination = destination.resolve()
    target = (destination / member_name).resolve()

    return target == destination or destination in target.parents


def extract_zip(zip_path):

    output_folder = EXTRACT_FOLDER / zip_path.stem

    if output_folder.exists():
        logging.info(f"Already extracted: {zip_path.name}")
        return "skipped"

    try:
        with ZipFile(zip_path, "r") as zip_ref:

            for member in zip_ref.infolist():
                if not is_safe_path(output_folder, member.filename):
                    raise ValueError(
                        f"Unsafe ZIP path: {member.filename}"
                    )

            output_folder.mkdir(parents=True, exist_ok=True)
            zip_ref.extractall(output_folder)

        logging.info(f"Successfully extracted: {zip_path.name}")
        return "success"

    except (BadZipFile, OSError, ValueError) as error:

        if output_folder.exists():
            shutil.rmtree(output_folder)

        logging.error(f"Failed: {zip_path.name} | {error}")
        return "failed"


def main():

    if not ZIP_FOLDER.exists():
        logging.error("ZIP folder not found.")
        return

    EXTRACT_FOLDER.mkdir(parents=True, exist_ok=True)

    zip_files = list(ZIP_FOLDER.glob("*.zip"))

    if not zip_files:
        logging.warning("No ZIP files found.")
        return

    successful = 0
    failed = 0
    skipped = 0

    for zip_path in zip_files:

        result = extract_zip(zip_path)

        if result == "success":
            successful += 1
        elif result == "failed":
            failed += 1
        else:
            skipped += 1

    logging.info(
        f"Completed | Successful: {successful} "
        f"| Failed: {failed} | Skipped: {skipped}"
    )


if __name__ == "__main__":
    main()

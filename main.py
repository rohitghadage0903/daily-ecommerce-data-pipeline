
import subprocess
import sys
import logging
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent
LOG_DIR = BASE_DIR / "logs"

LOG_DIR.mkdir(exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler(LOG_DIR / "pipeline.log"),
        logging.StreamHandler()
    ]
)

def run_step(script, step_name):

    logging.info(f"Starting: {step_name}")

    script_path = BASE_DIR / script

    subprocess.run(
        [sys.executable, str(script_path)],
        cwd=BASE_DIR,
        check=True
    )

    logging.info(f"Completed: {step_name}")


def main():

    start_time = datetime.now()

    logging.info("=" * 50)
    logging.info("DAILY E-COMMERCE PIPELINE STARTED")
    logging.info("=" * 50)

    try:

        run_step(
            "src/extraction/api_extraction.py",
            "API Extraction"
        )

        run_step(
            "src/transformation/data_cleaning.py",
            "Data Cleaning"
        )

        run_step(
            "src/loading/s3_uploader.py",
            "S3 Upload"
        )

        logging.info("PIPELINE COMPLETED SUCCESSFULLY")

    except subprocess.CalledProcessError as error:

        logging.exception(
            f"PIPELINE FAILED. Exit code: {error.returncode}"
        )
        raise

    finally:

        duration = datetime.now() - start_time

        logging.info(f"Execution Duration: {duration}")
        logging.info("=" * 50)


if __name__ == "__main__":
    main()

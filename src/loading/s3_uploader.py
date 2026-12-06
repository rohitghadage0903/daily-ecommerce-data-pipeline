from pathlib import Path
import boto3

BUCKET_NAME = "daily-ecommerce-pipeline-rmg-2026"
BASE_DIR = Path(__file__).resolve().parents[2]  # daily-ecommerce-data-pipeline
DATA_DIR = BASE_DIR / "data"


def upload_directory(local_dir: Path, s3_prefix: str, s3_client) -> None:
    if not local_dir.exists():
        print(f"Skipping missing folder: {local_dir}")
        return

    for file_path in local_dir.rglob("*"):
        if file_path.is_file():
            relative_path = file_path.relative_to(DATA_DIR).as_posix()
            s3_key = relative_path if not s3_prefix else f"{s3_prefix}/{relative_path}"
            s3_client.upload_file(str(file_path), BUCKET_NAME, s3_key)
            print(f"Uploaded: {s3_key}")


def main() -> None:
    print("Starting S3 Data Upload...")
    s3 = boto3.client("s3")
    upload_directory(DATA_DIR / "raw", "raw", s3)
    upload_directory(DATA_DIR / "processed", "processed", s3)
    print("S3 Data Upload Completed Successfully!")


if __name__ == "__main__":
    main()

import pandas as pd
import json
from pathlib import Path
from datetime import datetime

RAW_DIR = Path("data/raw")
PROCESSED_DIR = Path("data/processed")

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

today = datetime.now().strftime("%Y%m%d")


def load_json(filename):

    file_path = RAW_DIR / filename

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def clean_products():

    data = load_json(f"products_{today}.json")
    df = pd.DataFrame(data)

    df = df.drop_duplicates(subset=["id"])
    df = df.dropna(subset=["id", "title", "price"])

    df["price"] = pd.to_numeric(df["price"], errors="coerce")
    df["stock"] = pd.to_numeric(df["stock"], errors="coerce")

    df = df[df["price"] >= 0]

    df.to_csv(PROCESSED_DIR / "products_clean.csv", index=False)

    print("Products cleaned:", len(df))


def clean_users():

    data = load_json(f"users_{today}.json")
    df = pd.DataFrame(data)

    df = df.drop_duplicates(subset=["id"])
    df = df.dropna(subset=["id", "firstName", "lastName"])

    df["email"] = df["email"].astype(str).str.lower().str.strip()

    df.to_csv(PROCESSED_DIR / "users_clean.csv", index=False)

    print("Users cleaned:", len(df))


def clean_carts():

    data = load_json(f"carts_{today}.json")
    df = pd.DataFrame(data)

    df = df.drop_duplicates(subset=["id"])
    df = df.dropna(subset=["id", "userId"])

    df["total"] = pd.to_numeric(df["total"], errors="coerce")
    df["discountedTotal"] = pd.to_numeric(
        df["discountedTotal"], errors="coerce"
    )

    df.to_csv(PROCESSED_DIR / "carts_clean.csv", index=False)

    print("Carts cleaned:", len(df))


if __name__ == "__main__":

    clean_products()
    clean_users()
    clean_carts()

    print("\nData Cleaning Completed Successfully!")

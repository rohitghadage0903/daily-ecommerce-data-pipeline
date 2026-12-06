
import requests
import json
from pathlib import Path
from datetime import datetime

BASE_URL = "https://dummyjson.com"

OUTPUT_DIR = Path("data/raw")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def fetch_all_data(endpoint, data_key):

    all_records = []
    limit = 100
    skip = 0

    while True:

        url = f"{BASE_URL}/{endpoint}"

        params = {
            "limit": limit,
            "skip": skip
        }

        response = requests.get(url, params=params, timeout=30)
        response.raise_for_status()

        data = response.json()

        records = data[data_key]
        all_records.extend(records)

        print(f"{endpoint}: Fetched {len(records)} records")

        skip += limit

        if skip >= data["total"]:
            break

    return all_records


def save_json(data, filename):

    file_path = OUTPUT_DIR / filename

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

    print(f"Saved: {file_path}")


def main():

    timestamp = datetime.now().strftime("%Y%m%d")

    products = fetch_all_data("products", "products")
    users = fetch_all_data("users", "users")
    carts = fetch_all_data("carts", "carts")

    save_json(products, f"products_{timestamp}.json")
    save_json(users, f"users_{timestamp}.json")
    save_json(carts, f"carts_{timestamp}.json")

    print("\nAll API data extraction completed!")
    print("Products:", len(products))
    print("Users:", len(users))
    print("Carts:", len(carts))


if __name__ == "__main__":
    main()

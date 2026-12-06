
import requests

url = "https://dummyjson.com/products"

limit = 10
skip = 0

all_products = []

while True:

    params = {
        "limit": limit,
        "skip": skip
    }

    response = requests.get(
        url,
        params=params,
        timeout=30
    )

    response.raise_for_status()

    data = response.json()

    products = data["products"]

    all_products.extend(products)

    print("Fetched:", len(products))

    skip += limit

    if skip >= data["total"]:
        break

print("\nTotal Products Fetched:", len(all_products))

print("\nFirst 5 Products:")

for product in all_products[:5]:
    print(product["id"], product["title"], product["price"])

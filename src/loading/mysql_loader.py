
import pandas as pd
from sqlalchemy import create_engine, text
from pathlib import Path

PROCESSED_DIR = Path("data/processed")

DB_USER = "user"
DB_PASSWORD = "Passward"
DB_HOST = "localhost"
DB_NAME = "ecommerce_db"

connection_string = (
    f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}"
    f"@{DB_HOST}/{DB_NAME}"
)

engine = create_engine(connection_string)


def load_csv(filename, table_name, columns):

    file_path = PROCESSED_DIR / filename

    df = pd.read_csv(file_path)

    # Keep only columns available in MySQL table
    df = df[columns]

    df.to_sql(
        name=table_name,
        con=engine,
        if_exists="append",
        index=False
    )

    print(f"{table_name}: Loaded {len(df)} records")


if __name__ == "__main__":

    # Clear previous data before loading fresh snapshot
    with engine.begin() as connection:
        connection.execute(text("DELETE FROM products"))
        connection.execute(text("DELETE FROM users"))
        connection.execute(text("DELETE FROM carts"))

    load_csv(
        "products_clean.csv",
        "products",
        ["id", "title", "category", "price", "stock", "brand", "rating"]
    )

    load_csv(
        "users_clean.csv",
        "users",
        ["id", "firstName", "lastName", "email", "gender", "age", "phone"]
    )

    load_csv(
        "carts_clean.csv",
        "carts",
        ["id", "userId", "total", "discountedTotal",
         "totalProducts", "totalQuantity"]
    )

    print("\nMySQL Data Loading Completed!")

import pathlib
import sqlite3
import sys


db = pathlib.Path("data/shopflow.db")

if not db.exists():
    sys.exit(
        "data/shopflow.db not found - run: "
        "python data/build_shopflow.py"
    )


with sqlite3.connect(db) as con:
    tables = [
        "customers",
        "products",
        "orders",
        "order_items",
        "returns",
        "support_tickets",
        "web_sessions",
    ]

    for table in tables:
        count = con.execute(
            f"SELECT COUNT(*) FROM {table}"
        ).fetchone()[0]

        print(f"{table:<18} {count:>6}")
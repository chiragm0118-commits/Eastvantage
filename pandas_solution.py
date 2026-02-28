import sqlite3
import pandas as pd

def fetch_data():

    try:
        conn = sqlite3.connect("data/database.db")

        customers = pd.read_sql("SELECT * FROM customer", conn)
        orders = pd.read_sql("SELECT * FROM orders", conn)
        sales = pd.read_sql("SELECT * FROM sales", conn)
        items = pd.read_sql("SELECT * FROM items", conn)

        df = customers.merge(orders, on="customer_id") \
                      .merge(sales, on="order_id") \
                      .merge(items, on="item_id")

        df = df[(df.age >= 18) & (df.age <= 35)]

        result = df.groupby(
            ["customer_id", "age", "item_name"]
        )["quantity"].sum().reset_index()

        result = result[result.quantity > 0]

        return result

    except Exception as e:
        print("Error:", e)

    finally:
        conn.close()


def write_csv(df):

    df.columns = ["Customer", "Age", "Item", "Quantity"]

    df.to_csv(
        "output_pandas.csv",
        sep=";",
        index=False
    )


if __name__ == "__main__":

    data = fetch_data()

    write_csv(data)
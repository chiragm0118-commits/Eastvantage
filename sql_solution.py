import sqlite3
import csv

def fetch_data():
    try:
        conn = sqlite3.connect("data/database.db")
        cursor = conn.cursor()

        query = """
        SELECT 
            c.customer_id,
            c.age,
            i.item_name,
            SUM(s.quantity) as quantity
        FROM customer c
        JOIN orders o ON c.customer_id = o.customer_id
        JOIN sales s ON o.order_id = s.order_id
        JOIN items i ON s.item_id = i.item_id
        WHERE c.age BETWEEN 18 AND 35
        GROUP BY c.customer_id, c.age, i.item_name
        HAVING quantity > 0
        """

        cursor.execute(query)
        rows = cursor.fetchall()

        return rows

    except Exception as e:
        print("Database error:", e)

    finally:
        conn.close()


def write_csv(data):
    try:
        with open("output_sql.csv", "w", newline="") as file:
            writer = csv.writer(file, delimiter=";")
            writer.writerow(["Customer", "Age", "Item", "Quantity"])
            writer.writerows(data)

    except Exception as e:
        print("File error:", e)


if __name__ == "__main__":
    data = fetch_data()
    write_csv(data)
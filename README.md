Eastvantage Data Engineer Assignment

Overview This project implements the Eastvantage Data Engineer
Assignment using two approaches: 1. SQL solution 2. Pandas (Python)
solution

The program connects to a SQLite database, retrieves transaction data,
filters customers aged 18–35, calculates the total quantity of each item
purchased per customer, and exports the results to CSV files.

  --------------------------------------------------
  Project Structure
  --------------------------------------------------
  Database Connection (Python)

  import sqlite3

  # connect to SQLite database conn =
  sqlite3.connect(“data/database.db”)

  # create cursor cursor = conn.cursor()

  print(“Connected to database”)
  --------------------------------------------------

Setup Instructions

1.  Install Dependencies

pip install pandas

OR

pip install -r requirements.txt

  --------------------------------------------------
  2. Run SQL Solution
  --------------------------------------------------
  3. Run Pandas Solution

  python pandas_solution.py

  This script: - reads database tables using
  pandas - performs joins and aggregation -
  generates output_pandas.csv
  --------------------------------------------------

Output Format Example

Customer;Age;Item;Quantity 1;21;x;10 2;23;x;1 2;23;y;1 2;23;z;1 3;35;z;2

------------------------------------------------------------------------

Author Chirag Mohan

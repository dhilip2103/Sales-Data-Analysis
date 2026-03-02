import pandas as pd
import matplotlib.pyplot as plt
from db_connection import connect_db


def load_csv_to_db():
    conn = connect_db()
    df = pd.read_csv("data/Superstore.csv", encoding="latin1")
    print("Columns in CSV:", df.columns)  # Debug check
    df.to_sql("sales", conn, if_exists="replace", index=False)
    conn.close()


def total_sales():
    conn = connect_db()
    query = 'SELECT SUM("Sales") FROM sales'
    result = pd.read_sql_query(query, conn)
    conn.close()
    return result.iloc[0, 0]


def sales_by_category():
    conn = connect_db()
    query = """
    SELECT "Category", SUM("Sales") as total
    FROM sales
    GROUP BY "Category"
    """
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df


def sales_by_date():
    conn = connect_db()
    query = """
    SELECT "Order Date", SUM("Sales") as total
    FROM sales
    GROUP BY "Order Date"
    """
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df


def plot_graphs():
    # Category Graph
    category_df = sales_by_category()
    category_df.plot(kind="bar", x="Category", y="total")
    plt.title("Sales by Category")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

    # Date Graph
    date_df = sales_by_date()
    date_df.plot(kind="line", x="Order Date", y="total")
    plt.title("Sales by Date")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()
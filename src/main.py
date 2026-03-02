from analysis import load_csv_to_db, total_sales, plot_graphs

def main():
    print("Loading CSV data into database...")
    load_csv_to_db()

    print("Total Sales:", total_sales())

    print("Generating graphs...")
    plot_graphs()


if __name__ == "__main__":
    main()
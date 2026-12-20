# Name: Shaumadeep Jana
# Roll Number: ERP-RU-25-11341
# Unit: 5
# Question Number: 5.1

import pandas as pd
import numpy as np

def main():
    data = [
        [1001, "2026-11-01", "East", "Electronics", "Mouse", 2, 500],
        [1002, "2026-11-02", "West", "Stationery", "Notebook", 5, 80],
        [1003, "2026-11-03", "North", "Electronics", "Keyboard", 1, 1200],
        [1004, "2026-11-04", "South", "Furniture", "Chair", 2, 2500],
        [1005, "2026-11-05", "East", "Stationery", "Pen", 10, 20],
        [1006, "2026-11-06", "West", "Electronics", "Monitor", 1, 8500],
        [1007, "2026-11-07", "North", "Furniture", "Desk", 1, 6000],
        [1008, "2026-11-08", "South", "Stationery", "Folder", 4, 50],
        [1009, "2026-11-09", "East", "Electronics", "Mouse", 3, 500],
        [1010, "2026-11-10", "West", "Furniture", "Chair", 1, 2500],
        [1011, "2026-11-11", "North", "Stationery", "Pen", 8, 20],
        [1012, "2026-11-12", "South", "Electronics", "Keyboard", 2, 1200],
        [1013, "2026-11-13", "East", "Furniture", "Desk", 1, 6000],
        [1014, "2026-11-14", "West", "Stationery", "Notebook", 6, 80],
        [1015, "2026-11-15", "North", "Electronics", "Monitor", 1, 8500],
        [1015, "2026-11-15", "North", "Electronics", "Monitor", 1, 8500]
    ]
    columns = ["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]
    df = pd.DataFrame(data, columns=columns)
    df.loc[2, "Units_Sold"] = np.nan
    df.loc[6, "Region"] = np.nan

    print("--- ORIGINAL DATA ---")
    print(df.to_string(index=False))
    df = df.drop_duplicates()
    df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
    df["Region"] = df["Region"].fillna(df["Region"].mode()[0])

    # Series arithmetic creates the Total_Sales column.
    df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]
    print("\n--- CLEANED DATA ---")
    print(df.to_string(index=False))
    print("\nSelected rows using loc:")
    print(df.loc[df["Total_Sales"] > 1000, ["Order_ID", "Product", "Total_Sales"]].to_string(index=False))
    print("\nFirst five rows using iloc:")
    print(df.iloc[:5].to_string(index=False))
    print("\n--- REGION SUMMARY ---")
    print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
    print("\n--- CATEGORY SUMMARY ---")
    print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
    print("\n--- DESCRIPTIVE STATISTICS ---")
    print(df.describe().round(2))
    df.to_csv("cleaned_sales.csv", index=False)
    print("\nSaved cleaned_sales.csv")

if __name__ == "__main__":
    main()

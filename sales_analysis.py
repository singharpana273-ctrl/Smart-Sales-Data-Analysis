Smart Sales Data Analysis

STEP 1 – IMPORT PANDAS LIBRARY


[ ]

import pandas as pd

print("Smart Sales Data Analysis")
print("Pandas Library Imported Successfully")
Smart Sales Data Analysis
Pandas Library Imported Successfully
STEP 2 – CREATE SALES DATASET


[ ]

data = {
    'Product': ['Laptop', 'Mobile', 'Keyboard', 'Mouse', 'Monitor'],
    'Quantity': [2, 5, 4, 6, 3],
    'Price': [45000, 15000, 800, 500, 12000]
}

print(data)
{'Product': ['Laptop', 'Mobile', 'Keyboard', 'Mouse', 'Monitor'], 'Quantity': [2, 5, 4, 6, 3], 'Price': [45000, 15000, 800, 500, 12000]}
STEP 3 – CREATE PANDAS DATAFRAME


[ ]

df = pd.DataFrame(data)

print("Sales DataFrame:")
print(df)
Sales DataFrame:
    Product  Quantity  Price
0    Laptop         2  45000
1    Mobile         5  15000
2  Keyboard         4    800
3     Mouse         6    500
4   Monitor         3  12000
STEP 4 – CALCULATE TOTAL SALES


[ ]

df['Total Sales'] = df['Quantity'] * df['Price']

print("Total Sales:")
print(df)
Total Sales:
    Product  Quantity  Price  Total Sales
0    Laptop         2  45000        90000
1    Mobile         5  15000        75000
2  Keyboard         4    800         3200
3     Mouse         6    500         3000
4   Monitor         3  12000        36000
STEP 5 – EXPORT SALES DATA TO CSV FILE


[ ]
df.to_csv("sales_data.csv", index=False)

print("Sales Data Exported Successfully")
Sales Data Exported Successfully
STEP 6 – IMPORT SALES DATA FROM CSV FILE


[ ]
new_df = pd.read_csv("sales_data.csv")

print("Imported Sales Data:")
print(new_df)
Imported Sales Data:
    Product  Quantity  Price  Total Sales
0    Laptop         2  45000        90000
1    Mobile         5  15000        75000
2  Keyboard         4    800         3200
3     Mouse         6    500         3000
4   Monitor         3  12000        36000
STEP 7 – FINAL SALES ANALYSIS


[ ]
print("Final Sales Report")
print(new_df)

print("Total Sales Amount:")
print(new_df['Total Sales'].sum())
Final Sales Report
    Product  Quantity  Price  Total Sales
0    Laptop         2  45000        90000
1    Mobile         5  15000        75000
2  Keyboard         4    800         3200
3     Mouse         6    500         3000
4   Monitor         3  12000        36000
Total Sales Amount:
207200
Colab paid products
-
Cancel contracts here

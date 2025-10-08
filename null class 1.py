import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# Read the SQL file
with open('internship.sql', 'r') as sql_file:
    sql_script = sql_file.read()

# Connect to an in-memory SQLite database
conn = sqlite3.connect(':memory:')
cursor = conn.cursor()

# Execute the SQL script to create and populate tables
cursor.executescript(sql_script)

# SQL query to get the top 5 products
query = """
SELECT
    s.sku_name,
    s.category,
    SUM(o.qty_ordered) AS total_quantity
FROM
    order_detail o
JOIN
    sku_detail s ON o.sku_id = s.id
WHERE
    s.category = 'Mobiles & Tablets'
    AND STRFTIME('%Y', o.order_date) = '2022'
    AND o.is_valid = 1
GROUP BY
    s.sku_name, s.category
ORDER BY
    total_quantity DESC
LIMIT 5;
"""

# Execute the query and fetch data into a pandas DataFrame
df = pd.read_sql_query(query, conn)

# Display the top 5 products
print("Top 5 Products by Sales in 2022 for 'Mobiles & Tablets'")
print(df)

# Generate the horizontal bar chart
plt.figure(figsize=(10, 6))
plt.barh(df['sku_name'], df['total_quantity'], color='skyblue')
plt.xlabel('Total Quantity Ordered')
plt.ylabel('Product Name')
plt.title('Top 5 Selling Mobiles & Tablets in 2022')
plt.gca().invert_yaxis()  # To display the top product at the top
plt.tight_layout()
plt.savefig('top_5_products_by_quantity.png')

# Close the connection
conn.close()

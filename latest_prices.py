import sqlite3

conn = sqlite3.connect("market_data.db")
cur = conn.cursor()

cur.execute("""
SELECT p.product, p.price, p.timestamp
FROM prices p
JOIN (
    SELECT product, MAX(timestamp) AS max_ts
    FROM prices
    GROUP BY product
) latest
ON p.product = latest.product AND p.timestamp = latest.max_ts
ORDER BY p.product;
""")

for row in cur.fetchall():
    print(row)

conn.close()

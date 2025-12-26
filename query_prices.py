import sqlite3

conn = sqlite3.connect("market_data.db")
cursor = conn.cursor()

cursor.execute("""
SELECT product, price, timestamp
FROM prices
ORDER BY timestamp DESC
""")

rows = cursor.fetchall()

for r in rows:
    print(r)

conn.close()

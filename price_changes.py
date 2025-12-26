import sqlite3

conn = sqlite3.connect("market_data.db")
cur = conn.cursor()

# Finds last 2 prices per product and computes change
cur.execute("""
WITH ranked AS (
  SELECT
    product,
    price,
    timestamp,
    ROW_NUMBER() OVER (PARTITION BY product ORDER BY timestamp DESC) AS rn
  FROM prices
),
latest AS (
  SELECT product, price AS latest_price, timestamp AS latest_ts
  FROM ranked
  WHERE rn = 1
),
previous AS (
  SELECT product, price AS prev_price, timestamp AS prev_ts
  FROM ranked
  WHERE rn = 2
)
SELECT
  l.product,
  p.prev_price,
  l.latest_price,
  ROUND(l.latest_price - p.prev_price, 2) AS change,
  p.prev_ts,
  l.latest_ts
FROM latest l
JOIN previous p ON l.product = p.product
ORDER BY ABS(l.latest_price - p.prev_price) DESC;
""")

rows = cur.fetchall()
conn.close()

print("\n---- PRICE CHANGES (latest vs previous) ----")
if not rows:
    print("Not enough history yet. Run insert_run_and_prices.py one more time.")
else:
    for product, prev_p, latest_p, change, prev_ts, latest_ts in rows:
        direction = "⬆️" if change > 0 else ("⬇️" if change < 0 else "—")
        print(f"{product:25} {prev_p:6.2f} → {latest_p:6.2f}  ({direction} {change:+.2f})")
        print(f"  prev: {prev_ts} | latest: {latest_ts}")

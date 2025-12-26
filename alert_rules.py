import sqlite3

THRESHOLD_DROP = -1.00   # alert if price drops by ₹/£/whatever 1.00 or more
THRESHOLD_RISE =  2.00   # alert if price rises by 2.00 or more (optional)

conn = sqlite3.connect("market_data.db")
cur = conn.cursor()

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
  FROM ranked WHERE rn = 1
),
previous AS (
  SELECT product, price AS prev_price, timestamp AS prev_ts
  FROM ranked WHERE rn = 2
)
SELECT
  l.product,
  p.prev_price,
  l.latest_price,
  ROUND(l.latest_price - p.prev_price, 2) AS change,
  p.prev_ts,
  l.latest_ts
FROM latest l
JOIN previous p ON l.product = p.product;
""")

rows = cur.fetchall()
conn.close()

print("\n---- ALERT CHECK ----")
any_alert = False

for product, prev_p, latest_p, change, prev_ts, latest_ts in rows:
    if change <= THRESHOLD_DROP:
        any_alert = True
        print(f"🚨 PRICE DROP ALERT: {product}")
        print(f"   {prev_p:.2f} → {latest_p:.2f}  ({change:+.2f})")
        print(f"   prev: {prev_ts} | latest: {latest_ts}\n")

    elif change >= THRESHOLD_RISE:
        any_alert = True
        print(f"⚠️ PRICE RISE ALERT: {product}")
        print(f"   {prev_p:.2f} → {latest_p:.2f}  ({change:+.2f})")
        print(f"   prev: {prev_ts} | latest: {latest_ts}\n")

if not any_alert:
    print("No alerts triggered.")

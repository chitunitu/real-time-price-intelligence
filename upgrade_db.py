import sqlite3

conn = sqlite3.connect("market_data.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS runs (
    run_id INTEGER PRIMARY KEY AUTOINCREMENT,
    note TEXT,
    started_at DATETIME DEFAULT CURRENT_TIMESTAMP
)
""")

cur.execute("""
ALTER TABLE prices ADD COLUMN run_id INTEGER
""")
# If you run this twice, it will error because the column already exists — that's fine.

conn.commit()
conn.close()
print("DB upgraded")

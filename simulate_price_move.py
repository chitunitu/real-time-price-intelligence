import sqlite3

conn = sqlite3.connect("market_data.db")
cur = conn.cursor()

# New run
cur.execute("INSERT INTO runs (note) VALUES (?)", ("simulated market move",))
run_id = cur.lastrowid

# Simulate changes: one drop, one rise, one same
data = [
    ("A Light in the Attic", 49.99, "books.toscrape.com", run_id),  # DROP
    ("Tipping the Velvet", 55.10, "books.toscrape.com", run_id),    # RISE
    ("Soumission", 50.10, "books.toscrape.com", run_id),            # SAME
]

cur.executemany("""
INSERT INTO prices (product, price, source, run_id)
VALUES (?, ?, ?, ?)
""", data)

conn.commit()
conn.close()
print(f"Inserted simulated run_id={run_id}")

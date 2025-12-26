import sqlite3

conn = sqlite3.connect("market_data.db")
cursor = conn.cursor()

data = [
    ("A Light in the Attic", 51.77, "books.toscrape.com"),
    ("Tipping the Velvet", 53.74, "books.toscrape.com"),
    ("Soumission", 50.10, "books.toscrape.com")
]

cursor.executemany("""
INSERT INTO prices (product, price, source)
VALUES (?, ?, ?)
""", data)

conn.commit()
conn.close()

print("Prices inserted")

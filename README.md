# real-time-price-intelligence

Real-time e-commerce price tracking, SQL history, and alerting system built with Python + SQLite.

This project shows how to:
- Track product prices over time
- Store a full price history in a database
- Detect price changes / drops
- Run alert rules on top of the data

---

## Features

- 📊 **Price history DB** – SQLite schema for products and price snapshots  
- ⚡ **Real-time inserts** – easy scripts to push new prices as they’re scraped  
- 🔔 **Alert engine** – rule-based alerts when prices change or cross thresholds  
- 🔎 **Query helpers** – scripts to get latest prices and change reports  
- 🧪 **Simulation** – tool to simulate price moves for quick testing

---

## Tech stack

- Python 3
- SQLite
- Standard library (`sqlite3`, `datetime`, etc.)

---

## Project structure

```text
create_db.py              # Create initial SQLite schema
upgrade_db.py             # Apply DB schema upgrades (if needed)

insert_price.py           # Insert a single price snapshot
insert_run_and_prices.py  # Insert a batch of prices for a scrape run

latest_prices.py          # View latest price per product
price_changes.py          # Report price changes over time
query_prices.py           # Generic query helpers

alert_rules.py            # Define + evaluate alert rules
simulate_price_move.py    # Generate fake price moves for testing

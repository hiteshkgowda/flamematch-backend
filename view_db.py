import sqlite3

conn = sqlite3.connect('db.sqlite3')
cursor = conn.cursor()

# Get all tables
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = cursor.fetchall()

print("Tables in database:")
for table in tables:
    print(f"- {table[0]}")
    # Get column info
    cursor.execute(f"PRAGMA table_info({table[0]})")
    columns = cursor.fetchall()
    print("  Columns:")
    for col in columns:
        print(f"    {col[1]} ({col[2]})")
    # Get some data
    cursor.execute(f"SELECT * FROM {table[0]} LIMIT 5")
    rows = cursor.fetchall()
    print(f"  Sample data (first 5 rows):")
    for row in rows:
        print(f"    {row}")
    print()

conn.close()
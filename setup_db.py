import sqlite3

print("Initializing enterprise database...")

# 1. Connect to the database (This creates the file if it doesn't exist)
connection = sqlite3.connect("inventory.db")

# A cursor is our tool for executing SQL commands
cursor = connection.cursor()

# 2. Define the Schema (Create the table)
# We use standard SQL data types: INTEGER, TEXT, and REAL (for decimals)
cursor.execute('''
    CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        stock INTEGER NOT NULL,
        price REAL NOT NULL
    )
''')

# Clear the table in case you run this script multiple times (Idempotency)
cursor.execute('DELETE FROM products')

# 3. Prepare our initial data
initial_data = [
    ("Laptop", 15, 1200.00),
    ("Monitor", 30, 300.00),
    ("Wireless Mouse", 50, 25.50)
]

# 4. Insert the data into the database
# We use '?' placeholders to inject data. This prevents SQL Injection attacks.
cursor.executemany('''
    INSERT INTO products (name, stock, price) 
    VALUES (?, ?, ?)
''', initial_data)

# 5. Commit (save) the transaction and close the connection
connection.commit()
connection.close()

print("SUCCESS: Database 'inventory.db' created and populated with 3 items.")
# A List containing Dictionary records
inventory_database = [
    {"id": 101, "name": "Laptop", "stock": 15, "price": 1200.00},
    {"id": 102, "name": "Monitor", "stock": 30, "price": 300.00},
    {"id": 103, "name": "Wireless Mouse", "stock": 50, "price": 25.50}
]

print("--- Enterprise Inventory System ---")

# Iterate through the list using a 'for' loop
for item in inventory_database:
    # Access dictionary values using their keys
    item_id = item["id"]
    name = item["name"]
    stock = item["stock"]
    
    # Format the output clearly
    print(f"ID: {item_id} | Product: {name} | Quantity: {stock}")
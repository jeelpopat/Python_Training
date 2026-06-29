# Our in-memory database
inventory_database = [
    {"id": 101, "name": "Laptop", "stock": 15, "price": 1200.00},
    {"id": 102, "name": "Monitor", "stock": 30, "price": 300.00},
    {"id": 103, "name": "Wireless Mouse", "stock": 50, "price": 25.50}
]

# Function 1: Display the inventory
def display_inventory():
    print("\n--- Enterprise Inventory System ---")
    for item in inventory_database:
        print(f"ID: {item['id']} | Product: {item['name']} | Quantity: {item['stock']}")
    print("-----------------------------------\n")

# Function 2: Update stock dynamically
def update_stock(item_id, new_quantity):
    """Updates the stock of a given item by its ID."""
    for item in inventory_database:
        if item["id"] == item_id:
            item["stock"] = new_quantity
            print(f"SUCCESS: '{item['name']}' stock updated to {new_quantity}.")
            return  # Exit the function once we find the item
    
    # If the loop finishes and we didn't return, the ID doesn't exist
    print(f"ERROR: Item with ID {item_id} not found in database.")

# --- Execution ---
# 1. Show initial state
display_inventory()

# 2. Simulate a shipment arriving (update laptop stock)
update_stock(101, 45)

# 3. Simulate a typo (try to update a fake ID)
update_stock(999, 10)

# 4. Show final state
display_inventory()
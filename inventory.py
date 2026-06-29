import sqlite3

class InventoryManager:
    # 1. The Constructor (__init__)
    # This runs automatically the moment we create an "instance" of this class.
    def __init__(self, db_name="inventory.db"):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        print("[System] Database connection established.")

    # 2. Instance Methods (Functions inside a class)
    # Notice that every method takes 'self' as the first parameter. 
    # 'self' allows the method to access the connection we made in __init__.
    def display_inventory(self):
        self.cursor.execute("SELECT id, name, stock, price FROM products")
        items = self.cursor.fetchall()

        print("\n--- Enterprise Inventory System (OOP) ---")
        for item in items:
            print(f"ID: {item[0]} | Product: {item[1]} | Quantity: {item[2]}")
        print("-----------------------------------------\n")

    def update_stock(self, item_id, new_quantity):
        self.cursor.execute("SELECT name FROM products WHERE id = ?", (item_id,))
        result = self.cursor.fetchone()

        if result:
            self.cursor.execute("UPDATE products SET stock = ? WHERE id = ?", (new_quantity, item_id))
            self.conn.commit()
            print(f"SUCCESS: '{result[0]}' stock updated to {new_quantity}.")
        else:
            print(f"ERROR: Item with ID {item_id} not found.")

    def close_connection(self):
        # Always clean up system resources when finished
        self.conn.close()
        print("[System] Database connection closed.")


# --- Execution (The "Main" Block) ---
# This check ensures the code below only runs if we run this script directly,
# not if we import this class into another file (a major enterprise best practice).
if __name__ == "__main__":
    
    # 1. Instantiate the Class (Create an object)
    manager = InventoryManager()
    
    # 2. Call the methods using dot notation
    manager.display_inventory()
    manager.update_stock(2, 45) # Let's update the Monitor this time
    manager.display_inventory()
    
    # 3. Clean up
    manager.close_connection()
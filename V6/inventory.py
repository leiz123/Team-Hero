from csv_utils import read_csv, write_csv
from helper_utils import ask_int

def load_inventory():
    filename = "data/inventory.csv"
    inventory = []
    rows = read_csv(filename)

    if not rows:
        print("Inventory file is empty. Please input")
        return inventory

    print(f"{'Item ID':^10} | {'Name':^20} | {'Category':^15} | {'Quantity':^8} | {'Weight':^8} | {'Value':^10} |")

    for row in rows:
        item = {
            "item_id": row["item_id"],
            "name": row["item_name"],
            "category": row["category"],
            "quantity": int(row["quantity"]),
            "weight": float(row["weight"]),
            "value": float(row["value"])
        }
                
        inventory.append(item)     
                
        print(f"{item['item_id']:^10} | {item['name']:^20} | {item['category']:^15} | {item['quantity']:^8} | {item['weight']:^8} | {item['value']:^10} |")      
    
    return inventory

def add_inventory():
    inventory = load_inventory()
    print()

    while True:
        item_id = input("Item ID: ").strip()

        found = False

        for item in inventory:
            if item["item_id"].lower() == item_id.lower():
                found = True
                break

        if item_id == "":
            print("Item ID cannot be empty.")
        elif found:
            print("Item ID already exists. Please enter another ID.")
        else:
            break

    item_name = input("Item name: ")
    category = input("Category: ")
    quantity = ask_int("Quantity: ")
    weight = ask_int("Weight: ")
    value = ask_int("Value: ")

    inventory.append({
        "item_id": item_id,
        "name": item_name,
        "category": category,
        "quantity": quantity,
        "weight": weight,
        "value": value
    })

    records = []

    for row in inventory:
        records.append({
            "item_id": row["item_id"],
            "item_name": row["name"],
            "category": row["category"],
            "quantity": row["quantity"],
            "weight": row["weight"],
            "value": row["value"]
        })

    fieldnames = ["item_id","item_name","category","quantity","weight","value"]
    write_csv("data/inventory.csv", records, fieldnames)

    return inventory

def edit_inventory():
    inventory = load_inventory()
    print()

    item_id = input("Enter the Item ID to edit: ").strip()
    found = False

    for item in inventory:
        if item["item_id"].lower() == item_id.lower():
            found = True
            break

    if found:
        new_name = input("Enter new item name: ")
        new_category = input("Enter new category: ")
        new_quantity = ask_int("Quantity: ")
        new_weight = ask_int("Weight: ")
        new_value = ask_int("Value: ")

        item["name"] = new_name
        item["category"] = new_category
        item["weight"] = new_weight
        item["quantity"] = new_quantity
        item["value"] = new_value

        print("Inventory item updated successfully.")

    else:
        print("Item ID not found.")

    records = []

    for row in inventory:
        records.append({
            "item_id": row["item_id"],
            "item_name": row["name"],
            "category": row["category"],
            "quantity": row["quantity"],
            "weight": row["weight"],
            "value": row["value"]
        })

    fieldnames = ["item_id","item_name","category","quantity","weight","value"]
    write_csv("data/inventory.csv", records, fieldnames)

    return inventory

def remove_inventory():
    inventory = load_inventory()

    while True:
        item_id = input("Enter the Item ID to remove: ").strip()
        found = False

        for index, item in enumerate(inventory):
            if item["item_id"].lower() == item_id.lower():
                found = True
                inventory.pop(index)
                break

        if found:
            records = []

            for row in inventory:
                records.append({
                    "item_id": row["item_id"],
                    "item_name": row["name"],
                    "category": row["category"],
                    "quantity": row["quantity"],
                    "weight": row["weight"],
                    "value": row["value"]
                })

            fieldnames = ["item_id","item_name","category","quantity","weight","value"]

            write_csv("data/inventory.csv", records, fieldnames)
            print("Inventory item removed successfully.")
            return inventory
        else:
            print("Item ID not found. Please try again.")

def inventory_menu():
    while True:
        print("=========== INVENTORY ===========")
        print("[1] View inventory")
        print("[2] Add item")
        print("[3] Update item")
        print("[4] Remove item")
        print("[5] Exit")

        choice = str(input("Enter choice (1-5):"))
        
        if choice == "1":
            load_inventory()
        elif choice == "2":
            add_inventory()
        elif choice == "3":
            edit_inventory()
        elif choice == "4":
            remove_inventory()
        elif choice == "5":
            print("Exit ")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 5.")

from csv_utils import read_csv, write_csv

def load_inventory():
    filename = "data/inventory.csv"
    inventory = []
    rows = read_csv(filename)

    if not rows:
        print("Inventory file is empty. Please input")
        return inventory

    print(f"{'Name':^20} | {'Category':^15} | {'Quantity':^8} | {'Weight':^8} | {'Value':^10} |")

    for row in rows:
        item = {
            "name": row["item_name"],
            "category": row["category"],
            "quantity": int(row["quantity"]),
            "weight": float(row["weight"]),
            "value": float(row["value"])
        }
                
        inventory.append(item)     
                
        if item["quantity"] == 0:
            print("Input quantity inventory on row number", len(inventory) + 1,".") 
        
        print(f"{item['name']:^20} | {item['category']:^15} | {item['quantity']:^8} | {item['weight']:^8} | {item['value']:^10} |")      
    
    return inventory

def add_inventory():
    inventory = load_inventory()
    print()
    while True:
        found = False
        item_name = input("Item name: ").strip()

        for item in inventory: 
            if item['name'].lower() == item_name.lower():
                found = True
                break

        if found:
            quantity = int(input("Additional quantity: "))
            item["quantity"] += quantity

        else:
            category = input("Category: ")
            quantity = int(input("Quantity: "))
            weight = float(input("Weight: "))
            value = float(input("Value: "))

        if not found:
            inventory.append({
            "name": item_name,
            "category": category,
            "quantity": int(quantity),
            "weight": float(weight),
            "value": float(value)
            })

        records = []

        for row in inventory: 
            records.append({
                "item_name": row["name"],
                "category": row["category"],
                "quantity": row["quantity"],
                "weight": row["weight"],
                "value": row["value"]
            })  

        fieldnames = ["item_name", "category", "quantity", "weight", "value"]
        write_csv("data/inventory.csv", records, fieldnames)
        choice = input("Add another item? (y/n): ")

        if choice.lower() != "y":
            break

    return inventory

def edit_inventory():
    inventory = load_inventory()
    print()

    item_name = input("Enter the item name to edit: ")

    found = False

    for item in inventory:
        if item["name"].lower() == item_name.lower():
            found = True
            break

    if found:
        new_name = input("Enter new item name: ")
        category = input("Enter new category: ")
        weight = input("Enter new weight: ")
        quantity = input("Enter new quantity: ")
        value = input("Enter new value: ")

        item["name"] = new_name
        item["category"] = category
        item["weight"] = float(weight)
        item["quantity"] = int(quantity)
        item["value"] = float(value)
        
    else:
        print("Item not found.")

    records = []

    for row in inventory:
        records.append({
            "item_name": row["name"],
            "category": row["category"],
            "quantity": row["quantity"],
            "weight": row["weight"],
            "value": row["value"]
        })

    fieldnames = ["item_name", "category", "quantity", "weight", "value"]
    write_csv("data/inventory.csv", records, fieldnames)
    return inventory

def remove_inventory():
    inventory = load_inventory()

    while True:
        print("\n")
        item_name = input("Which item do you want to remove? (Enter Name): ").strip()
        print("\n")

        try:
            for index, item in enumerate(inventory):
                if item["name"].lower() == item_name.lower():
                    inventory.pop(index)

                    records = []

                    for row in inventory:
                        records.append({
                            "item_name": row["name"],
                            "category": row["category"],
                            "quantity": row["quantity"],
                            "weight": row["weight"],
                            "value": row["value"]
                        })

                    fieldnames = ["item_name", "category", "quantity", "weight", "value"]
                    write_csv("data/inventory.csv", records, fieldnames)
                    
                    updated = load_inventory()
                    print()
                    return updated

            raise ValueError("Item not found. Please try again.")
          
        except ValueError as e:
            print(e)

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

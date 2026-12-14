import csv
from archive.load_inventory import load_inventory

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


       
    with open("inventory.csv", "w", newline="") as file:
        fieldnames = ["item_name", "category", "quantity", "weight", "value"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()

        for row in inventory:
            writer.writerow ({
                "item_name": row["name"],
                "category": row["category"],
                "quantity": row["quantity"],
                "weight": row["weight"],
                "value": row["value"]
                })

    return inventory

edit_inventory()
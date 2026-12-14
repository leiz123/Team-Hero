import csv
from load_inventory import load_inventory 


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
            inventory.append(
            {
            "name": item_name,
            "category": category,
            "quantity": int(quantity),
            "weight": float(weight),
            "value": float(value)
            }
                )
            
        with open("inventory.csv", "w", newline="") as file:
            fieldnames = ["item_name", "category", "quantity", "weight", "value"]
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()

            for row in inventory: 
                writer.writerow({
                    "item_name": row["name"],
                    "category": row["category"],
                    "quantity": row["quantity"],
                    "weight": row["weight"],
                    "value": row["value"]
                })  

        choice = input("Add another item? (y/n): ")

        if choice.lower() != "y":
         break

    return inventory

add_inventory()
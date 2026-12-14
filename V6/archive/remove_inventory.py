import csv
from archive.load_inventory import load_inventory 
        
        
print("\n")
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
                    
                    updated = load_inventory()
                    print()
                    return updated

            raise ValueError("Item not found. Please try again.")
          
        except ValueError as e:
            print(e)


            

remove_inventory()   


import csv

def load_inventory():
    filename = "inventory.csv"
    inventory = []

    with open(filename, "r", newline="") as file:
        inventoryreader = csv.DictReader(file)
        
        if inventoryreader.fieldnames is None:
            print("Inventory file is empty. Please input")
            return(inventory)
    
    with open(filename, "r", newline="") as file:
        inventoryreader = csv.DictReader(file)

        print(f"{'Name':^20} | {'Category':^15} | {'Quantity':^8} | {'Weight':^8} | {'Value':^10} |")


        for row in inventoryreader:
                item = {
                    "name": row["item_name"],
                    "category": row["category"],
                    "quantity": int(row["quantity"]),
                    "weight": float(row["weight"]),
                    "value": float(row["value"])
                }
                
                inventory.append(item)     
                
                if item["quantity"] == 0:
                    print("Input quantity inventory on row number", inventoryreader.line_num,".") 
                
                #print(f"{item['name']:^20} | {item['category']:^15} | {item['quantity']:^8} | {item['weight']:^8} | {item['value']:^10} |")      
    return inventory
#    if inventoryreader.fieldnames is None:
#        print("Inventory file is empty. Please input")
#        return(inventory)`
load_inventory()
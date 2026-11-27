def inventory_menu():
    while True:
        print("=========== INVENTORY ===========")
        print("[1] View inventory")
        print("[2] Add item")
        print("[3] Update item")
        print("[4] Remove item")
        print("[5] Exit")

        choice = int(input("Enter choice (1-5):"))
        
        if choice == 1:
            # Pseudocode for viewing inventory
            # 1. Load data/inventory.csv
            # 2. Print the inventory data in a readable format
            # 3. Return to the inventory menu
            print("view inventory")
        elif choice == 2:
            # Pseudocode for adding an item
            # 1. Prompt user for item details (name, weight, quantity, etc.)
            # 2. Append the new item to data/inventory.csv
            # 3. Print a confirmation message
            # 4. Return to the inventory menu

            # edge cases:
            # - missing item detail (missing name, weight, quantity, etc)
            # - incorrect input type (for example, weight = 123CAT456DOG - how can we prevent this input?)
            # - negative number input for weight, quantity, value
            print("add item")
        elif choice == 3:
            # Pseudocode for updating an item
            # 1. Prompt user for the item to update (item name)
            # 2. Prompt user for new item details
            # 3. Update the item in data/inventory.csv
            # 4. Print a confirmation message
            # 5. Return to the inventory menu

            # edge cases:
            # - missing item detail (missing name, weight, quantity, etc)
            # - incorrect input type (for example, weight = 123CAT456DOG - how can we prevent this input?)
            # - negative number input for weight, quantity, value
            print("update item")
        elif choice == 4:
            # Pseudocode for removing an item
            # 1. Prompt user for the item to remove (ask for item name? if yes, what if there are multiple items with same item name?)
            # 2. Remove the item from data/inventory.csv
            # 3. Print a confirmation message
            # 4. Return to the inventory menu

            # edge cases:
            # - attempt to remove non-existing item
            print("remove item")
        elif choice == 5:
            print("Exit ")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 5.")

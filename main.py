import settings
import inventory
import household_registry
import priority_ranking
import best_pack
import release_packs
import reports

seed = 10292
setting = settings.get_group_settings(seed)
maximum_pack_weight = setting[0]
points_per_infant = setting[1]
points_per_senior = setting[2]
points_per_pwd = setting[3]
points_if_house_damaged = setting[4]

print("==============================================================")
print("   BAYANIHAN Relief Pack Planner - Barangay San Roque")
print("   Group: Team Hero | Group Seed:", seed)
print("   Settings (from get_group_settings):")
print("     Maximum pack weight ... ", maximum_pack_weight, "kg")
print("     Priority points ....... +{} per infant, +{} per senior citizen, +{} per PWD, +{} if the house was damaged"
    .format(points_per_infant, points_per_senior, points_per_pwd, points_if_house_damaged))
print("==============================================================")

# Load item type data from data/inventory.csv
# Print "Loaded {} item types from data/inventory.csv"
# Load household data from data/households.csv
# Print "Loaded {} households from data/households.csv"

while True:
    print("=========== MAIN MENU ===========")
    print("[1] Inventory (view/add/update/remove)")
    print("[2] Household registry")
    print("[3] Priority ranking")
    print("[4] Build the best pack")
    print("[5] Release packs")
    print("[6] Reports")
    print("[7] Exit")

    choice = int(input("Enter choice (1-7):"))
        
    if choice == 1:
        # Pass data from inventory.csv to inventory.inventory_menu()
        # inventory.inventory_menu(inventory)
        inventory.inventory_menu() # placeholder for now
    elif choice == 2:
        # Pass data from households.csv to household_registry.display_household_registry()
        # household_registry.display_household_registry(households)
        print("run household_registry.py")
    elif choice == 3:
        # Pass data from households.csv to priority_ranking.get_priority_ranking()
        # priority_ranking.get_priority_ranking(households)
        with open("priority_ranking.py") as f:
                    exec(f.read())
    elif choice == 4:
        # Pass data from inventory.csv to best_pack.build_best_pack()
        # best_pack.build_best_pack(inventory)
        with open("best_pack.py") as f:
            exec(f.read())
    elif choice == 5:
        # Pass data from inventory.csv and households.csv to release_packs.release_packs()
        # release_packs.release_packs(inventory, households)
        print("run release_packs.py")
    elif choice == 6:
        # Pass data from inventory.csv and households.csv to reports.generate_reports()
        # reports.generate_reports(inventory, households)
        print("run reports.py")
    elif choice == 7:
        print("Exit ")
    else:
        print("Invalid choice. Please enter a number between 1 and 7.")
    
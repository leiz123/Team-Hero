import settings
import inventory
#import household_registry
import best_pack
import release_packs
import reports

seed = 10292

def print_project_details():
    [maximum_pack_weight, points_per_infant, points_per_senior, points_per_pwd, points_if_house_damaged] = settings.get_group_settings(seed)

    print("==============================================================")
    print("   BAYANIHAN Relief Pack Planner - Barangay San Roque")
    print("   Group: Team Hero | Group Seed:", seed)
    print("   Settings (from get_group_settings):")
    print("     Maximum pack weight ... ", maximum_pack_weight, "kg")
    print("     Priority points ....... +{} per infant, +{} per senior citizen,".format(points_per_infant, points_per_senior))
    print("                             +{} per PWD, +{} if the house was damaged".format(points_per_pwd, points_if_house_damaged))
    print("==============================================================")

def print_inventory_count():
    [rows, inventory_file_directory] = inventory.inventory_menu()
    items = rows[1:]    # skip the header and get only row 2 onwards
    count = 0

    for item in items:
        count += 1

    print("Loaded {} item types from {}.".format(count, inventory_file_directory))

def print_household_count():
    [rows, household_file_directory] = household_registry.load_households()
    items = rows[1:]    # skip the header and get only row 2 onwards
    count = 0

    for item in items:
        count += 1

    print("Loaded {} item types from {}.".format(count, household_file_directory))

def main():
    print_project_details()
    #print_inventory_count()
    #print_household_count()

    while True:
        print("=========== MAIN MENU ===========")
        print("[1] Inventory (view/add/update/remove)")
        print("[2] Household registry")
        print("[3] Priority ranking")
        print("[4] Build the best pack")
        print("[5] Release packs")
        print("[6] Reports")
        print("[7] Exit")

        choice = str(input("Enter choice (1-7): "))
            
        if choice == "1":
            inventory.inventory_menu()
        #elif choice == "2":
            #household_registry.load_households()
        elif choice == "3":
            import priority_ranking
            priority_ranking.print_ranking()
        elif choice == "4":
            # Pass data from inventory.csv to best_pack.build_best_pack()
            # best_pack.build_best_pack(inventory)
            best_pack.print_best_pack()
        elif choice == "5":
            # Pass data from inventory.csv and households.csv to release_packs.release_packs()
            # release_packs.release_packs(inventory, households)
            release_packs.release_packs()
        elif choice == "6":
            # Pass data from inventory.csv and households.csv to reports.generate_reports()
            # reports.generate_reports(inventory, households)
            print("run reports.py")
        elif choice == "7":
            return
        else:
            print("Invalid choice. Please enter a whole number between 1 and 7.")

main()

    
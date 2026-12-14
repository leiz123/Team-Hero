import settings
import inventory
import household_registry
import priority_ranking
import best_pack
import release_packs
import reports
from csv_utils import read_csv

def print_project_details():
    [maximum_pack_weight, points_per_infant, points_per_senior, points_per_pwd, points_if_house_damaged] = settings.get_group_settings(settings.GROUP_SEED)

    print("==============================================================")
    print("   BAYANIHAN Relief Pack Planner - Barangay San Roque")
    print("   Group: Team Hero | Group Seed:", settings.GROUP_SEED)
    print("   Settings (from get_group_settings):")
    print("     Maximum pack weight ... ", maximum_pack_weight, "kg")
    print("     Priority points ....... +{} per infant, +{} per senior citizen,".format(points_per_infant, points_per_senior))
    print("                             +{} per PWD, +{} if the house was damaged".format(points_per_pwd, points_if_house_damaged))
    print("==============================================================")

def print_loaded_counts():
    inventory_records = read_csv("data/inventory.csv")
    household_records = read_csv("data/households.csv")

    inventory_count = len(inventory_records)
    household_count = len(household_records)

    print("Loaded {} item types from data/inventory.csv.".format(inventory_count))
    print("Loaded {} households from data/households.csv.".format(household_count))

def main():
    print_project_details()
    print_loaded_counts()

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
        elif choice == "2":
            household_registry.household_menu()
        elif choice == "3":
            ranked = priority_ranking.generate_rankings()
            priority_ranking.print_ranking(ranked)
        elif choice == "4":
            best_pack.print_best_pack()
        elif choice == "5":
            release_packs.release_packs()
        elif choice == "6":
            reports.generate_reports()
        elif choice == "7":
            return
        else:
            print("Invalid choice. Please enter a whole number between 1 and 7.")

main()

    
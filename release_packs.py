import csv
import os
from datetime import date
import settings
import best_pack

# own function, replace in next version
def load_inventory():
    inventory = []

    with open("data/inventory.csv", "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            item = [
                row["item_id"],
                row["item_name"],
                int(row["quantity"]),
                float(row["weight"]),
                float(row["value"]),
                row["category"]
            ]

            inventory.append(item)

    return inventory

# own function, replace in next version
def save_inventory(inventory):
    with open("data/inventory.csv", "w", newline="", encoding="utf-8") as file:
        fieldnames = [
            "item_id",
            "item_name",
            "category",
            "quantity",
            "weight",
            "value"
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()

        for item in inventory:
            writer.writerow({
                "item_id": item[0],
                "item_name": item[1],
                "category": item[5],
                "quantity": item[2],
                "weight": item[3],
                "value": item[4]
            })

# own function, replace in next version
def load_households():
    households = []

    with open("data/households.csv", "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            household = {
                "household_id": row["household_id"],
                "family_head": row["family_head"],
                "purok": row["purok"],
                "members": int(row["members"]),
                "seniors": int(row["seniors"]),
                "infants": int(row["infants"]),
                "pwds": int(row["pwds"]),
                "damaged": row["damaged"].strip().upper() == "TRUE"
            }

            households.append(household)

    return households

# own function, replace in next version
def calculate_priority(household, group_settings):
    points_per_infant = group_settings[1]
    points_per_senior = group_settings[2]
    points_per_pwd = group_settings[3]
    points_if_damaged = group_settings[4]

    score = 0

    score += household["infants"] * points_per_infant
    score += household["seniors"] * points_per_senior
    score += household["pwds"] * points_per_pwd

    if household["damaged"]:
        score += points_if_damaged

    return score

# own function, replace in next version
def rank_households(households, group_settings):
    for household in households:
        household["priority_score"] = calculate_priority(household, group_settings)

    households.sort(key=lambda household: (household["priority_score"], household["members"]), reverse=True)

    return households

# own function, replace in next version
def get_served_households():
    served_households = []

    if os.path.exists("data/distribution_log.csv"):
        with open("data/distribution_log.csv", "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                served_households.append(row["household_id"])

    return served_households


def build_best_pack(inventory, maximum_weight):
    # Prepare inventory rows using the original CSV column order
    rows = []

    for item in inventory:
        row = [
            item[0],  # item_id
            item[1],  # item_name
            item[5],  # category
            item[2],  # quantity
            item[3],  # weight
            item[4]   # value
        ]

        rows.append(row)

    # Sort items by weight, lightest first
    rows.sort(key=lambda row: float(row[4]))

    # Pass the prepared inventory to best_pack.py
    best_pack.rows = rows
    best_pack.pack = []

    # Run the existing recursive knapsack function
    pack = best_pack.knapsack(len(rows) - 1, maximum_weight)

    return pack

def calculate_pack_weight(pack):
    total_weight = 0

    for item in pack:
        total_weight += float(item[4])

    return total_weight

def calculate_pack_value(pack):
    total_value = 0

    for item in pack:
        total_value += float(item[5])

    return total_value

def print_pack(pack):
    print("\n" + "-" * 52)
    print(f"{'RELIEF PACK':^52}")
    print("-" * 52)

    for item in pack:
        name = item[1]
        weight = float(item[4])
        value = float(item[5])

        print(
            f"{name:<22} {weight:>8.2f} kg   P {value:>8.2f}"
        )

    total_weight = calculate_pack_weight(pack)
    total_value = calculate_pack_value(pack)

    print("-" * 52)
    print(
        f"{'TOTAL':<22} {total_weight:>8.2f} kg   P {total_value:>8.2f}"
    )
    print("-" * 52)

def deduct_inventory(inventory, pack):
    for packed_item in pack:
        for stock_item in inventory:
            if stock_item[0] == packed_item[0]:
                stock_item[2] -= 1
                break

def save_distribution_log(releases):
    file_exists = os.path.exists("data/distribution_log.csv")

    if file_exists:
        file_is_empty = os.path.getsize("data/distribution_log.csv") == 0
    else:
        file_is_empty = True

    with open("data/distribution_log.csv", "a", newline="", encoding="utf-8") as file:
        fieldnames = [
            "date",
            "household_id",
            "items",
            "total_weight"
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        if file_is_empty:
            writer.writeheader()

        for release in releases:
            writer.writerow(release)

def ask_household_count(maximum_households):
    while True:
        answer = input(
            "\nHow many households will receive relief packs? "
        ).strip()

        if answer.isdigit():
            household_count = int(answer)

            if 0 < household_count <= maximum_households:
                return household_count

        print("Invalid input. Please enter a number from 1 to", maximum_households)


def release_packs():
    seed = 10292
    group_settings = settings.get_group_settings(seed)
    maximum_weight = group_settings[0]
    
    inventory = load_inventory()
    households = load_households()

    served_households = get_served_households()

    ranked_households = rank_households(
        households, group_settings
    )

    # Remove households that have already received relief packs
    unserved_households = []

    for household in ranked_households:
        if household["household_id"] not in served_households:
            unserved_households.append(household)

    if len(unserved_households) == 0:
        print("\nAll registered households have already received relief packs.")
        

    print("\n" + "=" * 52)
    print(f"{'BAYANIHAN RELIEF PACK DISTRIBUTION':^52}")
    print("=" * 52)

    print("Maximum pack weight:", maximum_weight, "kg")
    print("Unserved households:", len(unserved_households))

    household_count = ask_household_count(
        len(unserved_households)
    )

    releases = []

    for household in unserved_households[:household_count]:

        # Create a pack using the current available inventory.
        pack = build_best_pack(inventory, maximum_weight)

        if len(pack) == 0:
            print("\nNo more available items can be packed.")
            break

        print("\nHousehold ID:", household["household_id"])
        print("Family Head:", household["family_head"])
        print("Purok:", household["purok"])
        print("Priority Score:", household["priority_score"])

        print_pack(pack)

        # Record the names of the selected items
        item_names = []

        for item in pack:
            item_names.append(item[1])

        total_weight = calculate_pack_weight(pack)

        # Deduct selected items from inventory
        deduct_inventory(inventory, pack)

        release = {
            "date": date.today().isoformat(),
            "household_id": household["household_id"],
            "items": "; ".join(item_names),
            "total_weight": round(total_weight, 2)
        }

        releases.append(release)

    # Save inventory and distribution records
    if len(releases) > 0:
        save_inventory(inventory)
        save_distribution_log(releases)

        print("\nDistribution completed successfully.")
        print("Total households served:", len(releases))
    else:
        print("\nNo relief packs were released.")
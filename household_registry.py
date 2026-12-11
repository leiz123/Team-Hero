import csv
"""Household registry operations for the Option C learning reference."""

# input/helper functions
def ask_choice(prompt, valid_choices):
    while True:
        answer = input(prompt).strip()

        if answer in valid_choices:
            return answer

        print("Invalid choice. Please try again.")

def ask_int(prompt, minimum=0, maximum=None):
    while True:
        answer = input(prompt).strip()

        if not answer.isdecimal():
            print("Please enter a valid whole number.")
            continue

        number = int(answer)

        if number < minimum:
            print(f"Please enter a number of at least {minimum}.")
            continue

        if maximum is not None and number > maximum:
            print(f"Please enter a number not greater than {maximum}.")
            continue

        return number

def ask_text(prompt):
    while True:
        answer = input(prompt).strip()

        if answer != "":
            return answer

        print("Input cannot be empty.")

def ask_yes_no(prompt):
    while True:
        answer = input(prompt + " (Yes/No): ").strip().lower()

        if answer == "yes" or answer == "y":
            return True
        elif answer == "no" or answer == "n":
            return False

        print("Please enter Yes or No.")

# csv read and write
def read_csv(filename):
    with open(filename, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        return list(reader)


def write_csv(filename, records):
    if not records:
        return

    fieldnames = list(records[0].keys())

    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(records)

# with open("data/households.csv", "r") as file:
#         read_csv = csv.DictReader(file)
# with open("data/households.csv", "w") as file:
#         write_csv = csv.DictReader(file)

# Check whether the ID starts with H- and has at least three digits.
def valid_household_id(household_id):
    if not household_id.startswith("H-"):
        return False

    digits = household_id[2:]
    if len(digits) < 3:
        return False

    return digits.isdecimal()


# Used when sorting household records by ID.
def get_household_id(household):
    return household["household_id"]


# Load household records from the CSV file.
def load_households():
    households = {}
    rows = read_csv("data/households.csv")

    for row in rows:
        try:
            household_id = str(row["household_id"]).strip().upper()
            head = str(row["family_head"]).strip()
            purok = str(row["purok"]).strip()
            members = int(row["members"])
            seniors = int(row["seniors"])
            infants = int(row["infants"])
            pwds = int(row["pwds"])
            damaged = str(row["damaged"]).strip().lower()

            if not valid_household_id(household_id):
                raise ValueError("household ID should look like H-001")

            # Check household information.
            valid = True
            if head == "" or purok == "":
                valid = False
            if members < 1:
                valid = False
            if seniors < 0 or seniors > members:
                valid = False
            if infants < 0 or infants > members:
                valid = False
            if pwds < 0 or pwds > members:
                valid = False
            if seniors + infants > members:
                valid = False

            if not valid:
                raise ValueError("invalid or inconsistent household figures")

            if damaged != "true" and damaged != "false":
                raise ValueError("invalid damaged flag or duplicate ID")
            if household_id in households:
                raise ValueError("invalid damaged flag or duplicate ID")

            if damaged == "true":
                is_damaged = True
            else:
                is_damaged = False

            household = {
                "household_id": household_id,
                "family_head": head,
                "purok": purok,
                "members": members,
                "seniors": seniors,
                "infants": infants,
                "pwds": pwds,
                "damaged": is_damaged
            }
            households[household_id] = household

        except (ValueError, KeyError, TypeError) as error:
            print(f"Warning: skipped bad household row ({error}).")

    return households


# Save all household records to the CSV file.
def save_households(households):
    records = []
    sorted_households = sorted(households.values(), key=get_household_id)

    for household in sorted_households:
        row = dict(household)
        if row["damaged"]:
            row["damaged"] = "TRUE"
        else:
            row["damaged"] = "FALSE"
        records.append(row)

    write_csv("data/households.csv", records)


# Display the household registry.
def print_households(households):
    if not households:
        print("No households registered yet.")
        return

    print("\n--- HOUSEHOLD REGISTRY ---")
    print(f"{'ID':7s} {'Family head':22s} {'Purok':19s} {'Size':>4s} {'Sr':>3s} {'Inf':>3s} {'PWD':>3s} {'Damaged':>7s}")
    print("-" * 80)

    sorted_households = sorted(households.values(), key=get_household_id)

    for record in sorted_households:
        household_id = record["household_id"]
        head = record["family_head"][:22]
        purok = record["purok"][:19]
        members = record["members"]
        seniors = record["seniors"]
        infants = record["infants"]
        pwds = record["pwds"]

        if record["damaged"]:
            damaged = "Yes"
        else:
            damaged = "No"

        print(f"{household_id:7s} {head:22s} {purok:19s} "
              f"{members:4d} {seniors:3d} {infants:3d} "
              f"{pwds:3d} {damaged:>7s}")


# Ask the user for household information.
def prompt_household_details(household_id):
    head = ask_text("Family head: ")
    purok = ask_text("Purok: ")
    members = ask_int("Number of members (minimum 1): ", minimum=1)

    while True:
        seniors = ask_int("Number of senior citizens: ", maximum=members)
        infants = ask_int("Number of infants: ", maximum=members)
        pwds = ask_int("Number of PWDs: ", maximum=members)

        if seniors + infants <= members:
            break

        print("Seniors and infants together cannot exceed the number of household members.")

    damaged = ask_yes_no("Was the house damaged?")

    household = {
        "household_id": household_id,
        "family_head": head,
        "purok": purok,
        "members": members,
        "seniors": seniors,
        "infants": infants,
        "pwds": pwds,
        "damaged": damaged
    }

    return household


# Add a new household.
def add_household(households):
    household_id = ask_text("New household ID (e.g., H-010): ")
    household_id = household_id.upper()

    if not valid_household_id(household_id):
        print("Invalid ID. Use H- followed by at least three digits.")
        return

    if household_id in households:
        print("A household with that ID already exists.")
        return

    household = prompt_household_details(household_id)
    households[household_id] = household
    save_households(households)
    print("New household saved.")


# Update an existing household.
def edit_household(households):
    household_id = ask_text("Household ID to update: ")
    household_id = household_id.upper()

    if household_id not in households:
        print("Household ID not found.")
        return

    print("Re-enter all details for", household_id)
    household = prompt_household_details(household_id)
    households[household_id] = household
    save_households(households)
    print("Household updated.")


# Remove a household that has not received relief packs.
def remove_household(households):
    household_id = ask_text("Household ID to remove: ")
    household_id = household_id.upper()

    if household_id not in households:
        print("Household ID not found.")
        return

    from distribution import get_served_ids
    served_ids = get_served_ids()

    if household_id in served_ids:
        print("Cannot remove a served household; keep the record for distribution history.")
        return

    confirm = ask_yes_no(f"Remove household {household_id}?")
    if confirm:
        del households[household_id]
        save_households(households)
        print("Household removed.")
    else:
        print("Removal cancelled.")


# Show the household registry menu until the user chooses Back.
def household_menu():
    while True:
        print("\n--- HOUSEHOLD REGISTRY ---")
        print("[1] View all  [2] View one  [3] Add  [4] Update  [5] Remove  [6] Back")
        choice = ask_choice("Choose (1-6): ", "123456")

        if choice == "6":
            return

        households = load_households()

        if choice == "1":
            print_households(households)

        elif choice == "2":
            household_id = ask_text("Household ID (e.g., H-001): ")
            household_id = household_id.upper()

            if household_id not in households:
                print("No household found. Use an ID like H-001.")
            else:
                selected = {household_id: households[household_id]}
                print_households(selected)

        elif choice == "3":
            add_household(households)

        elif choice == "4":
            edit_household(households)

        else:
            remove_household(households)
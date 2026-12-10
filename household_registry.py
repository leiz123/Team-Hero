"""Household registry operations for the Option C learning reference."""
import re
from data_files import read_csv, write_csv
from input_utils import ask_choice, ask_int, ask_text, ask_yes_no


def load_households():
    """Load households into a dictionary keyed by upper-case household ID."""
    households = {}
    for row in read_csv("households.csv"):
        try:
            household_id = str(row["household_id"]).strip().upper()
            head = str(row["family_head"]).strip()
            purok = str(row["purok"]).strip()
            members = int(row["members"])
            seniors = int(row["seniors"])
            infants = int(row["infants"])
            pwds = int(row["pwds"])
            damaged = str(row["damaged"]).strip().lower()
            if not re.fullmatch(r"H-\d{3,}", household_id):
                raise ValueError("household ID should look like H-001")
            if (not head or not purok or members < 1 or min(seniors, infants, pwds) < 0
                    or max(seniors, infants, pwds) > members or seniors + infants > members):
                raise ValueError("invalid or inconsistent household figures")
            if damaged not in ("yes", "no") or household_id in households:
                raise ValueError("invalid damaged flag or duplicate ID")
            households[household_id] = {
                "household_id": household_id, "family_head": head, "purok": purok,
                "members": members, "seniors": seniors, "infants": infants,
                "pwds": pwds, "damaged": damaged == "yes",
            }
        except (ValueError, KeyError, TypeError) as error:
            print(f"Warning: skipped bad household row ({error}).")
    return households


def save_households(households):
    """Save households as CSV rows with the Yes/No damaged flag."""
    records = []
    for household in sorted(households.values(), key=lambda h: h["household_id"]):
        row = dict(household)
        row["damaged"] = "Yes" if row["damaged"] else "No"
        records.append(row)
    write_csv("households.csv", records)



def print_households(households):
    """Display the registry with household composition and damage status."""
    if not households:
        print("No households registered yet.")
        return
    print("\n--- HOUSEHOLD REGISTRY ---")
    print(f"{'ID':7s} {'Family head':22s} {'Purok':19s} {'Size':>4s} {'Sr':>3s} {'Inf':>3s} {'PWD':>3s} {'Damaged':>7s}")
    print("-" * 80)
    for record in sorted(households.values(), key=lambda h: h["household_id"]):
        print(f"{record['household_id']:7s} {record['family_head'][:22]:22s} "
              f"{record['purok'][:19]:19s} {record['members']:4d} {record['seniors']:3d} "
              f"{record['infants']:3d} {record['pwds']:3d} "
              f"{'Yes' if record['damaged'] else 'No':>7s}")


def add_household(households):
    """Register a new unique household and immediately save it."""
    household_id = ask_text("New household ID (e.g., H-010): ").upper()
    if not re.fullmatch(r"H-\d{3,}", household_id):
        print("Invalid ID. Use H- followed by at least three digits.")
        return
    if household_id in households:
        print("A household with that ID already exists.")
        return
    households[household_id] = prompt_household_details(household_id)
    save_households(households)
    print("New household saved.")




def remove_household(households):
    """Delete an unserved household, preserving distribution history for served ones."""
    household_id = ask_text("Household ID to remove: ").upper()
    if household_id not in households:
        print("Household ID not found.")
        return
    from distribution import get_served_ids
    if household_id in get_served_ids():
        print("Cannot remove a served household; keep the record for distribution history.")
        return
    if ask_yes_no(f"Remove household {household_id}?"):
        del households[household_id]
        save_households(households)
        print("Household removed.")
    else:
        print("Removal cancelled.")


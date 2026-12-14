"""
Bayanihan Relief Pack Planner
Report generation module.

Reads the current inventory, household, and distribution CSV files.
Creates a dated text report without changing the source CSV files.
"""

import csv
import os
from datetime import date

def get_data_file(filename):
    """Use the project's data folder; fall back to the current folder for testing."""
    data_path = os.path.join("data", filename)

    if os.path.exists(data_path):
        return data_path

    return filename

def read_csv_file(filename, required_columns):
    """Read a CSV file and check that its required columns are present."""
    filepath = get_data_file(filename)

    with open(filepath, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        if reader.fieldnames is None:
            raise ValueError(filepath + " is empty or has no header.")

        missing_columns = [
            column for column in required_columns
            if column not in reader.fieldnames
        ]

        if missing_columns:
            raise ValueError(
                filepath + " is missing column(s): "
                + ", ".join(missing_columns)
            )

        return list(reader)

def generate_reports(inventory=None, households=None):
    """
    Generate report_<date>.txt.

    The optional parameters are retained for compatibility with the
    original project pseudocode. The current implementation reads the
    latest saved CSV data so the report reflects the latest releases
    and inventory changes.
    """

    # STEP 1: Load the three CSV files.
    try:
        household_records = read_csv_file(
            "households.csv",
            ["household_id", "family_head", "purok"]
        )

        inventory_records = read_csv_file(
            "inventory.csv",
            ["item_name", "category", "quantity"]
        )

        distribution_records = read_csv_file(
            "distribution_log.csv",
            ["household_id"]
        )

    except (OSError, csv.Error, ValueError) as error:
        print("\nUnable to generate report:", error)
        return None

    # STEP 2: Get the report date.
    report_date = date.today().isoformat()

    # STEP 3: Identify households already served.
    served_ids = set()

    for record in distribution_records:
        household_id = record["household_id"].strip()

        if household_id:
            served_ids.add(household_id)

    # STEP 4: Identify households not yet served.
    unserved_households = []

    for household in household_records:
        household_id = household["household_id"].strip()

        if household_id not in served_ids:
            unserved_households.append(household)

    unserved_households.sort(
        key=lambda household: household["household_id"]
    )

    # STEP 5: Calculate remaining inventory by category.
    category_totals = {}
    category_items = {}
    total_stock = 0

    try:
        for item in inventory_records:
            category = item["category"].strip()
            item_name = item["item_name"].strip()
            quantity = int(item["quantity"])

            if quantity < 0:
                raise ValueError(
                    "Negative inventory quantity found for " + item_name
                )

            if category not in category_totals:
                category_totals[category] = 0
                category_items[category] = []

            category_totals[category] += quantity
            category_items[category].append((item_name, quantity))
            total_stock += quantity

    except (ValueError, TypeError, KeyError) as error:
        print("\nUnable to calculate remaining stock:", error)
        return None

    # STEP 6: Generate the summary per purok.
    purok_summary = {}

    for household in household_records:
        purok = household["purok"].strip()
        household_id = household["household_id"].strip()

        if purok not in purok_summary:
            purok_summary[purok] = {
                "households": 0,
                "served": 0,
                "not_served": 0
            }

        purok_summary[purok]["households"] += 1

        if household_id in served_ids:
            purok_summary[purok]["served"] += 1
        else:
            purok_summary[purok]["not_served"] += 1

    # STEP 7: Prepare the text report.
    report = []

    report.append("=" * 72)
    report.append("BAYANIHAN RELIEF PACK PLANNER")
    report.append("DISTRIBUTION AND INVENTORY REPORT")
    report.append("=" * 72)
    report.append("Barangay: San Roque")
    report.append("Date Generated: " + report_date)
    report.append("")

    # SECTION 1: Households not yet served.
    report.append("1. HOUSEHOLDS NOT YET SERVED")
    report.append("-" * 72)

    if not unserved_households:
        report.append("All registered households have been served.")
    else:
        report.append(
            f"{'Household ID':<18}{'Family Head':<30}{'Purok':<18}"
        )
        report.append("-" * 72)

        for household in unserved_households:
            report.append(
                f"{household['household_id']:<18}"
                f"{household['family_head']:<30}"
                f"{household['purok']:<18}"
            )

    report.append("")
    report.append(
        "Total households not yet served: "
        + str(len(unserved_households))
    )
    report.append("")

    # SECTION 2: Remaining stock.
    report.append("2. REMAINING STOCK BY CATEGORY")
    report.append("-" * 72)

    if not category_totals:
        report.append("No inventory records found.")
    else:
        for category in sorted(category_totals):
            report.append("")
            report.append("Category: " + category)
            report.append(
                "Remaining units: " + str(category_totals[category])
            )

            for item_name, quantity in category_items[category]:
                report.append(
                    "  - " + item_name + ": " + str(quantity) + " units"
                )

    report.append("")
    report.append("TOTAL REMAINING STOCK: " + str(total_stock) + " units")
    report.append("TOTAL ITEM TYPES: " + str(len(inventory_records)))
    report.append("")

    # SECTION 3: Summary per purok.
    report.append("3. SUMMARY PER PUROK")
    report.append("-" * 72)
    report.append(
        f"{'Purok':<18}{'Households':>14}{'Served':>12}{'Not Served':>14}"
    )
    report.append("-" * 72)

    total_households = 0
    total_served = 0
    total_not_served = 0

    for purok in sorted(purok_summary):
        summary = purok_summary[purok]

        report.append(
            f"{purok:<18}"
            f"{summary['households']:>14}"
            f"{summary['served']:>12}"
            f"{summary['not_served']:>14}"
        )

        total_households += summary["households"]
        total_served += summary["served"]
        total_not_served += summary["not_served"]

    report.append("-" * 72)
    report.append(
        f"{'TOTAL':<18}"
        f"{total_households:>14}"
        f"{total_served:>12}"
        f"{total_not_served:>14}"
    )

    report.append("")
    report.append("=" * 72)
    report.append("END OF REPORT")
    report.append("=" * 72)

    # STEP 8: Save the report to a text file.
    filename = "data/report_" + report_date + ".txt"

    try:
        with open(filename, "w", encoding="utf-8") as file:
            file.write("\n".join(report) + "\n")

        print("\nReport successfully generated.")
        print("Saved as:", filename)
        return filename

    except OSError as error:
        print("\nError saving report:", error)
        return None
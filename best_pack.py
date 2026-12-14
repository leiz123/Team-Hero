from csv_utils import read_csv
from settings import get_group_settings, GROUP_SEED

rows=[]
pack=[]

def knapsack(n,limit):
    if n < 0 or limit <= 0:
        return pack

    weight = float(rows[n][4])
    qty = float(rows[n][3])

    if weight <= limit and qty>0:
        pack.append(rows[n])
        limit-=weight

    return knapsack (n-1,limit)

def build_best_pack_standalone():
    global rows, pack
    records = read_csv("data/inventory.csv")
    rows = []

    for record in records:
        row = [
            record["item_id"],
            record["item_name"],
            record["category"],
            record["quantity"],
            record["weight"],
            record["value"]
        ]

        rows.append(row)

    # Sort inventory in ascending order
    rows.sort(key=lambda row: float(row[5])) #changed from column 4 (weight) to column 5 (value)

    pack = []
    limit = get_group_settings(GROUP_SEED)[0]
    n = len(rows) - 1

    knapsack(n, limit)

    return pack


def print_best_pack():
    #This part prints output
    build_best_pack_standalone()
    total_weight = sum(float(row[4]) for row in pack)
    total_value = sum(float(row[5]) for row in pack)

    print(f"{'BEST PACK':^52}")
    print("-" * 52)

    for i in range(0, len(pack)):
        name = pack[i][1]
        weight = float(pack[i][4])
        value = f"P {float(pack[i][5]):.2f}"
        print(f"{name:<22} {weight:>8.2f} kg   {value:>10}")

    print("-" * 52)
    print(f"{'TOTAL':<22} {total_weight:>8.2f} kg   {total_value:>10}")

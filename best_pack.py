import csv
from settings import get_group_settings
with open("inventory.csv", mode="r", newline="", encoding="utf-8") as file:
    rows = list(csv.reader(file))


header = rows[0]
data_rows = rows[1:]
sorted_column = sorted(data_rows, key=lambda row: float(row[5]))
rows = [header] + sorted_column

seed=10292
pack=[]
n= sum(1 for row in rows)-1
limit=get_group_settings(seed)[0]

def knapsack(n,limit):
    weight = float(rows[n][4])
    qty = float(rows[n][3])

    if n==1 or limit==0:
        return pack

    elif weight <= limit and qty>0:
        pack.append(rows[n])
        limit-=weight
        #qty-=1 - deducted only when released
        return knapsack (n-1,limit)

    else:
        return knapsack (n-1,limit)



knapsack(n,limit)
total_weight=sum(float(row[4]) for row in pack)
total_value=f"P {sum(float(row[5]) for row in pack)}"

def print_best_pack():
    #This part prints output
    print(f"{'BEST PACK':^52}")
    print("-" * 52)

    for i in range(0, len(pack)):
        name = pack[i][1]
        weight = float(pack[i][4])
        value = f"P {float(pack[i][5]):.2f}"
        print(f"{name:<22} {weight:>8.2f} kg   {value:>10}")

    print("-" * 52)
    print(f"{'TOTAL':<22} {total_weight:>8.2f} kg   {total_value:>10}")

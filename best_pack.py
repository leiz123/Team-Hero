import csv

with open("inventory.csv", mode="r", newline="", encoding="utf-8") as file:
    rows = list(csv.reader(file))


header = rows[0]
data_rows = rows[1:]
sorted_column = sorted(data_rows, key=lambda row: float(row[5]))
rows = [header] + sorted_column


pack=[]
n= sum(1 for row in rows)-1
limit=5 #calculate formula from seed

def knapsack(n,limit):
    weight = float(rows[n][4])
    qty = int(rows[n][3])

    if n==1 or limit==0:
        return pack

    elif weight <= limit and qty>0:
        pack.append(rows[n])
        limit-=weight
        qty-=1
        return knapsack (n-1,limit)

    else:
        return knapsack (n-1,limit)



knapsack(n,limit)
total_weight=sum(float(row[4]) for row in pack)
total_value=sum(float(row[5]) for row in pack)

#This part prints output
print("\t\t\tBEST PACK")
print("----------------------------------------------------")

for i in range (0,len(pack)):
    print(pack[i][1],"\t\t", float(pack[i][4]),"kg", "\tP",float(pack[i][5]))

print("----------------------------------------------------")
print("TOTAL","\t\t\t",total_weight, "kg \tP", total_value)

# Disclaimer:
#       The following websites were used as reference:
#       https://docs.python.org/3/library/csv.html
#       https://docs.python.org/3/builtins/functions.html#sorted

# This program assumes "data/households.csv" is valid
# This will generate a csv file named "data/ranked_households.csv" as final output

import csv
from settings import get_group_settings

GROUP_SEED = 10292

def load_households():
    """Reads data/households.csv then returns list of household dictionaries."""
    households = []
    with open("data/households.csv", "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            row["members"] = int(row["members"])
            row["infants"] = int(row["infants"])
            row["seniors"] = int(row["seniors"])
            row["pwds"] = int(row["pwds"])
            row["damaged"] = row["damaged"].strip().upper() == "TRUE"
            households.append(row)

    return households

# Helper function for the sorted built-in function
def ranking_key(household):
    """Receives a scored household then returns its score and size as a tuple."""
    
    return (household["priority_score"], household["members"])


def rank_households(households, seed):
    """Receives household records and seed then returns the ranked list."""
   
    settings = get_group_settings(seed)
    infant_points = settings[1]
    senior_points = settings[2]
    pwd_points = settings[3]
    damage_points = settings[4]
    for household in households:
        score = 0
        score += household["infants"] * infant_points
        score += household["seniors"] * senior_points
        score += household["pwds"] * pwd_points
        if household["damaged"]:
            score += damage_points
        household["priority_score"] = score
    households.sort(key=ranking_key, reverse=True)
    rank = 1
    for household in households:
        household["rank"] = rank
        rank += 1
    return households


def save_rankings(households):
    """Receives ranked households then saves CSV and returns its filename."""
   
    filename = "data/ranked_households.csv"
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Rank", "Household ID", "Family Head", "Purok", "Members", "Priority Score"])
        for household in households:
            writer.writerow([household["rank"], household["household_id"], household["family_head"], household["purok"], household["members"], household["priority_score"]])
    return filename

# Sample Run
households = load_households()
ranked = rank_households(households, GROUP_SEED)
filename = save_rankings(ranked)

# This must print if a csv file has been succesfully created.
print("Ranking saved to", filename)

def print_ranking():
    with open("data/ranked_households.csv", "r", newline="") as file:
            reader = csv.DictReader(file)
    
            print(f"{'Rank':^8} | {'Household ID':^15} | {'Family Head':^25} | {'Purok':^10} | {'Members':^8} | {'Priority Score':^15} |")
    
            for row in reader:
                    house = {
                        "Rank": row["Rank"],
                        "Household ID": row["Household ID"],
                        "Family Head": (row["Family Head"]),
                        "Purok": (row["Purok"]),
                        "Members": (row["Members"]),
                        "Priority Score": (row["Priority Score"])
                    }
                        
                    if len(house) == 0:
                        print("No records found.") 
                    print(f"{house['Rank']:^8} | {house['Household ID']:^15} | {house['Family Head']:^25} | {house['Purok']:^10} | {house['Members']:^8} | {house['Priority Score']:^15} |")

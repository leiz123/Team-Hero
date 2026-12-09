# Disclaimer:
#       The following websites were used as reference:
#       https://docs.python.org/3/library/csv.html
#       https://docs.python.org/3/builtins/functions.html#sorted

# This program assumes "households.csv" is valid
# This will generate a csv file named "ranked_households.csv" as final output

import csv
from settings import get_group_settings

GROUP_SEED = 10292

def load_households():
    """Reads households.csv then returns list of household dictionaries."""
    households = []
    with open("households.csv", "r") as file:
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
   
    filename = "ranked_households.csv"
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
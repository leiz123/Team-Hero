<<<<<<< HEAD
# def_get_priority_ranking():
    # 1. Load household data from households.csv
    # 2. For each household, calculate priority points based on the criteria from settings.py
    # 3. Sort households by priority points in descending order
    # 4. Display the sorted list of households with their priority points
    # 5. If there are households with the same priority score, ties go to the bigger household (more members).
        # What if there are still ties? (same priority and same household size) - maybe sort by household ID?
    # 6. Display the final ranked list of households with their priority points and rank score
    # Rank | Household ID | Family Head | Purok | Members total | Priority score


# Version 1.0: Python implementation of the Household Priority Ranking pseudocode.
#
# Notes:
#       The 'households' input is currently hardcoded for testing purposes.
#       File-reading functionality has not yet been implemented.
# Todos:
#       Incorporate file-reading functionality.
#       Simplify and optimize the household ranking and sorting algorithm used.
#       Identify file-handling edge cases and implement appropriate error handling.

def rank_households(households):

    # STEP 1: Set priority points
    infant_points = 4
    senior_points = 1
    pwd_points = 2
    damage_points = 6

    # STEP 2: Calculate household priority
    for household in households:

        score = 0

        score += household["infants"] * infant_points
        score += household["seniors"] * senior_points
        score += household["pwds"] * pwd_points

        if household["damaged_house"] == "Yes":
            score += damage_points

        household["priority_score"] = score

    # STEP 3: Rank households using insertion sort
    for i in range(1, len(households)):

        current = households[i]
        j = i - 1

        while j >= 0 and (
            households[j]["priority_score"] < current["priority_score"]
            or (
                households[j]["priority_score"] == current["priority_score"]
                and households[j]["members"] < current["members"]
            )
        ):
            households[j + 1] = households[j]
            j -= 1

        households[j + 1] = current

    # STEP 4: Assign ranking numbers
    rank = 1

    for household in households:
        household["rank"] = rank
        rank += 1

    # STEP 5: Return the result
    return households


# SAMPLE INPUT
households = [

    {
        "id": "H01",
        "infants": 1,
        "seniors": 1,
        "pwds": 1,
        "damaged_house": "Yes",
        "members": 5
    },
    {
        "id": "H02",
        "infants": 2,
        "seniors": 0,
        "pwds": 0,
        "damaged_house": "Yes",
        "members": 4
    },
    {
        "id": "H03",
        "infants": 0,
        "seniors": 2,
        "pwds": 1,
        "damaged_house": "No",
        "members": 4
    }
]

# CALL THE FUNCTION
ranked_households = rank_households(households)

# DISPLAY THE RESULT
print("Rank | Household | Score |")

for household in ranked_households:
    print(
        household["rank"],
        household["id"],
        household["priority_score"],
    )
=======
# def_get_priority_ranking():
    # 1. Load household data from households.csv
    # 2. For each household, calculate priority points based on the criteria from settings.py
    # 3. Sort households by priority points in descending order
    # 4. Display the sorted list of households with their priority points
    # 5. If there are households with the same priority score, ties go to the bigger household (more members).
        # What if there are still ties? (same priority and same household size) - maybe sort by household ID?
    # 6. Display the final ranked list of households with their priority points and rank score
    # Rank | Household ID | Family Head | Purok | Members total | Priority score


# Version 1.0: Python implementation of the Household Priority Ranking pseudocode.
#
# Notes:
#       The 'households' input is currently hardcoded for testing purposes.
#       File-reading functionality has not yet been implemented.
# Todos:
#       Incorporate file-reading functionality.
#       Simplify and optimize the household ranking and sorting algorithm used.
#       Identify file-handling edge cases and implement appropriate error handling.

def rank_households(households):

    # STEP 1: Set priority points
    infant_points = 4
    senior_points = 1
    pwd_points = 2
    damage_points = 6

    # STEP 2: Calculate household priority
    for household in households:

        score = 0

        score += household["infants"] * infant_points
        score += household["seniors"] * senior_points
        score += household["pwds"] * pwd_points

        if household["damaged_house"] == "Yes":
            score += damage_points

        household["priority_score"] = score

    # STEP 3: Rank households using insertion sort
    for i in range(1, len(households)):

        current = households[i]
        j = i - 1

        while j >= 0 and (
            households[j]["priority_score"] < current["priority_score"]
            or (
                households[j]["priority_score"] == current["priority_score"]
                and households[j]["members"] < current["members"]
            )
        ):
            households[j + 1] = households[j]
            j -= 1

        households[j + 1] = current

    # STEP 4: Assign ranking numbers
    rank = 1

    for household in households:
        household["rank"] = rank
        rank += 1

    # STEP 5: Return the result
    return households


# SAMPLE INPUT
households = [

    {
        "id": "H01",
        "infants": 1,
        "seniors": 1,
        "pwds": 1,
        "damaged_house": "Yes",
        "members": 5
    },
    {
        "id": "H02",
        "infants": 2,
        "seniors": 0,
        "pwds": 0,
        "damaged_house": "Yes",
        "members": 4
    },
    {
        "id": "H03",
        "infants": 0,
        "seniors": 2,
        "pwds": 1,
        "damaged_house": "No",
        "members": 4
    }
]

# CALL THE FUNCTION
ranked_households = rank_households(households)

# DISPLAY THE RESULT
print("Rank | Household | Score |")

for household in ranked_households:
    print(
        household["rank"],
        household["id"],
        household["priority_score"],
    )
>>>>>>> 68df00bf9ae00500d3ffc031eced065bb1fcb043

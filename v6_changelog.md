*V6 Changelog*

**file structure**:
- created new file helper_utils.py that contain helper functions for validating inputs (originally from household_registry.py)

**settings.py**:
- Add GROUP_SEED variable which can be reused in other modules/files

**main.py**:
- Add function print_loaded_counts() in printing counts of household and inventory
- Integrate reports.py

**inventory.py**:
- Fixed an issue where item_id was not considered in view, add, update, remove inventory.
- Removed line of code where an error message is printed when qty reached 0 (for clarity purposes)
- Changed logic of add_inventory to check validation for existing/duplicate item IDs
- Changed logic of add_inventory, edit_inventory, and remove_inventory to use `item_id` as the unique identifier instea of the item name.
- Fixed an issue where the program crashes when invalid inputs are given to weight, qty, and value when adding or updating inventory

**priority_ranking.py**:
- fixed an issue where the program rashes when ranked_households.csv does not exist yet (fresh start)

**release_packs.py**:
- Removed local functions load_households(), calculate_priority(), and rank_households() to utilize existing functions from priority_ranking.py
- Fixed invalid print loop where user is asked how many households when len of unserved_households is 0 (added return statement)

**reports.py**:
- Changed the filepath where the report is saved
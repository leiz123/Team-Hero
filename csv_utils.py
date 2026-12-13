import csv

def read_csv(filename):
    with open(filename, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        return list(reader)

def write_csv(filename, records, fieldnames):
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(records)

def append_csv(filename, records, fieldnames):
    is_file_empty = True

    # check if the file exists and has content
    try:
        with open(filename, "r", encoding="utf-8") as file:
            is_file_empty = file.read(1) == ""  # read first character of the file 
    except FileNotFoundError:   # if file does not exist, will raise FileNotFoundError
        pass

    with open(filename, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        # if the file is empty, write the headers first
        if is_file_empty:
            writer.writeheader()

        writer.writerows(records)
# input/helper functions
def ask_choice(prompt, valid_choices):
    while True:
        answer = input(prompt).strip()

        if answer in valid_choices:
            return answer

        print("Invalid choice. Please try again.")

def ask_int(prompt, minimum=0, maximum=None):
    while True:
        answer = input(prompt).strip()

        if not answer.isdecimal():
            print("Please enter a valid whole number.")
            continue

        number = int(answer)

        if number < minimum:
            print(f"Please enter a number of at least {minimum}.")
            continue

        if maximum is not None and number > maximum:
            print(f"Please enter a number not greater than {maximum}.")
            continue

        return number

def ask_text(prompt):
    while True:
        answer = input(prompt).strip()

        if answer != "":
            return answer

        print("Input cannot be empty.")

def ask_yes_no(prompt):
    while True:
        answer = input(prompt + " (Yes/No): ").strip().lower()

        if answer == "yes" or answer == "y":
            return True
        elif answer == "no" or answer == "n":
            return False

        print("Please enter Yes or No.")
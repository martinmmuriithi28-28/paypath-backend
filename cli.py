MENU = """
===== PayPath =====
1. Add borrower
2. Add lender
3. Add loan
4. Record payment
5. View borrowers
6. View lenders
7. View loans
8. Update loan due date
9. Delete loan
0. Save and exit
"""


def show_menu():
    print(MENU)


def ask_text(prompt):
    while True:
        value = input(prompt).strip()
        if value != "":
            return value
        print("This cannot be empty. Try again.")


def ask_number(prompt):
    while True:
        text = input(prompt).strip()
        try:
            return int(text)
        except ValueError:
            print("Please type a whole number, like 5000.")
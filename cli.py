from validators import is_valid_phone, is_valid_date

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


def ask_phone(prompt):
    while True:
        phone = ask_text(prompt)
        if is_valid_phone(phone):
            return phone
        print("Use a Kenyan number like 0712345678.")


def ask_date(prompt):
    while True:
        date = ask_text(prompt)
        if is_valid_date(date):
            return date
        print("Use the format YYYY-MM-DD, like 2026-12-30.")


def show_list(title, items):
    print("---", title, "---")
    if len(items) == 0:
        print("Nothing here yet.")
    for item in items:
        print(item)


def add_borrower_screen(tracker):
    name = ask_text("Borrower name: ")
    phone = ask_phone("Phone number: ")
    try:
        tracker.add_borrower(name, phone)
        print("Borrower added.")
    except ValueError as error:
        print("Error:", error)


def add_lender_screen(tracker):
    name = ask_text("Lender name: ")
    phone = ask_phone("Phone number: ")
    try:
        tracker.add_lender(name, phone)
        print("Lender added.")
    except ValueError as error:
        print("Error:", error)


def add_loan_screen(tracker):
    show_list("Borrowers", tracker.borrowers)
    show_list("Lenders", tracker.lenders)
    borrower_id = ask_number("Borrower id: ")
    lender_id = ask_number("Lender id: ")
    amount = ask_number("Loan amount (KSh): ")
    due_date = ask_date("Due date (YYYY-MM-DD): ")
    try:
        tracker.add_loan(borrower_id, lender_id, amount, due_date)
        print("Loan added.")
    except ValueError as error:
        print("Error:", error)


def record_payment_screen(tracker):
    show_list("Loans", tracker.loans)
    loan_id = ask_number("Loan id: ")
    amount = ask_number("Payment amount (KSh): ")
    date = ask_date("Payment date (YYYY-MM-DD): ")
    try:
        tracker.record_payment(loan_id, amount, date)
        print("Payment recorded.")
    except ValueError as error:
        print("Error:", error)


def view_borrowers_screen(tracker):
    show_list("Borrowers", tracker.borrowers)


def view_lenders_screen(tracker):
    show_list("Lenders", tracker.lenders)


def view_loans_screen(tracker):
    show_list("Loans", tracker.loans)


def update_due_date_screen(tracker):
    show_list("Loans", tracker.loans)
    loan_id = ask_number("Loan id to update: ")
    new_date = ask_date("New due date (YYYY-MM-DD): ")
    try:
        tracker.update_due_date(loan_id, new_date)
        print("Due date updated.")
    except ValueError as error:
        print("Error:", error)


def delete_loan_screen(tracker):
    show_list("Loans", tracker.loans)
    loan_id = ask_number("Loan id to delete: ")
    answer = ask_text("Type yes to confirm: ").lower()
    if answer != "yes":
        print("Cancelled.")
        return
    try:
        tracker.delete_loan(loan_id)
        print("Loan deleted.")
    except ValueError as error:
        print("Error:", error)


def run_menu(tracker, save):
    actions = {
        "1": add_borrower_screen,
        "2": add_lender_screen,
        "3": add_loan_screen,
        "4": record_payment_screen,
        "5": view_borrowers_screen,
        "6": view_lenders_screen,
        "7": view_loans_screen,
        "8": update_due_date_screen,
        "9": delete_loan_screen,
    }
    while True:
        show_menu()
        choice = input("Choose an option: ").strip()
        if choice == "0":
            save(tracker)
            print("Saved. Goodbye!")
            break
        if choice in actions:
            actions[choice](tracker)  
            save(tracker)             
        else:
            print("Invalid option. Choose a number from the menu.")
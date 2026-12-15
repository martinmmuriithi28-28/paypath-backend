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

def show_list(title, items):
   
    print("---", title, "---")
    if len(items) == 0:
        print("Nothing here yet.")
    for item in items:
        print(item)


def add_borrower_screen(tracker):
    name = ask_text("Borrower name: ")
    phone = ask_text("Phone number: ")
    try:
        tracker.add_borrower(name, phone)
        print("Borrower added.")
    except ValueError as error:
        print("Error:", error)


def add_lender_screen(tracker):
    name = ask_text("Lender name: ")
    phone = ask_text("Phone number: ")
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
    due_date = ask_text("Due date (YYYY-MM-DD): ")
    try:
        tracker.add_loan(borrower_id, lender_id, amount, due_date)
        print("Loan added.")
    except ValueError as error:
        print("Error:", error)


def record_payment_screen(tracker):
    show_list("Loans", tracker.loans)
    loan_id = ask_number("Loan id: ")
    amount = ask_number("Payment amount (KSh): ")
    date = ask_text("Payment date (YYYY-MM-DD): ")
    try:
        tracker.record_payment(loan_id, amount, date)
        print("Payment recorded.")
    except ValueError as error:
        print("Error:", error)
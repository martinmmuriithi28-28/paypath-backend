import json

from models.borrower import Borrower
from models.lender import Lender
from models.loan import Loan
from models.payment import Payment
from tracker import Tracker
from logger import log_error

DB_FILE = "db.json"


def _to_dicts(items):
    result = []
    for item in items:
        result.append(item.to_dict())
    return result


def save(tracker, filename=DB_FILE):
    data = {
        "borrowers": _to_dicts(tracker.borrowers),
        "lenders": _to_dicts(tracker.lenders),
        "loans": _to_dicts(tracker.loans),
        "payments": _to_dicts(tracker.payments),
    }
    with open(filename, "w") as file:
        json.dump(data, file, indent=4)

def load(filename=DB_FILE):
    tracker = Tracker()
    try:
        with open(filename, "r") as file:
            data = json.load(file)
    except FileNotFoundError:
        return tracker
    except json.JSONDecodeError:
        log_error(f"{filename} is damaged and could not be read.")
        return tracker
    
    _load_people(tracker, data)
    _load_loans(tracker, data)
    _load_payments(tracker, data)
    return tracker

def _load_people(tracker, data):
    for item in data.get("borrowers", []):
        tracker.borrowers.append(Borrower(item["id"], item["name"], item["phone"]))
    for item in data.get("lenders", []):
        tracker.lenders.append(Lender(item["id"], item["name"], item["phone"]))

def _load_loans(tracker, data):
    for item in data.get("loans", []):
        borrower = tracker.find_borrower(item["borrower_id"])
        lender = tracker.find_lender(item["lender_id"])
        loan = Loan(item["id"], borrower, lender, item["amount"],
                    item["due_date"], item["balance"])
        tracker.loans.append(loan)
        
def _load_payments(tracker, data):
    for item in data.get("payments", []):
        loan = tracker.find_loan(item["loan_id"])
        payment = Payment(item["id"], loan, item["amount"], item["date"])
        loan.payments.append(payment)
        tracker.payments.append(payment)
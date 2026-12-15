import json

from models.borrower import Borrower
from models.lender import Lender
from models.loan import Loan
from models.payment import Payment
from tracker import Tracker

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
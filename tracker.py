from models.borrower import Borrower
from models.lender import Lender
from models.loan import Loan

class Tracker:
    def __init__(self):
        self.borrowers = []
        self.lenders = []
        self.loans = []
        self.payments = []

    def _next_id(self, items):
        biggest = 0
        for item in items:
            if item.id > biggest:
                biggest = item.id
        return biggest + 1
    
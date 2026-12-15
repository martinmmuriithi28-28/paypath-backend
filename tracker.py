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
    
    def add_borrower(self, name, phone):
        borrower = Borrower(self._next_id(self.borrowers), name, phone)
        self.borrowers.append(borrower)
        return borrower

    def add_lender(self, name, phone):
        lender = Lender(self._next_id(self.lenders), name, phone)
        self.lenders.append(lender)
        return lender
    
    def _find(self, items, item_id, label):
        for item in items:
            if item.id == item_id:
                return item
        raise ValueError(f"No {label} with id {item_id}.")

    def find_borrower(self, borrower_id):
        return self._find(self.borrowers, borrower_id, "borrower")

    def find_lender(self, lender_id):
        return self._find(self.lenders, lender_id, "lender")

    def find_loan(self, loan_id):
        return self._find(self.loans, loan_id, "loan")
    
    def add_loan(self, borrower_id, lender_id, amount, due_date):
        borrower = self.find_borrower(borrower_id)
        lender = self.find_lender(lender_id)
        loan = Loan(self._next_id(self.loans), borrower, lender, amount, due_date)
        self.loans.append(loan)
        return loan
    
    def record_payment(self, loan_id, amount, date):
        loan = self.find_loan(loan_id)
        payment = loan.make_payment(self._next_id(self.payments), amount, date)
        self.payments.append(payment)
        return payment
    
    def update_due_date(self, loan_id, new_date):
        loan = self.find_loan(loan_id)
        loan.due_date = new_date

    def delete_loan(self, loan_id):
        loan = self.find_loan(loan_id)
        self.loans.remove(loan)
        loan.borrower.loans.remove(loan)
        loan.lender.loans.remove(loan)
        for payment in loan.payments:
            self.payments.remove(payment)
    
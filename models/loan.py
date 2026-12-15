from models.payment import Payment

class Loan:
    def __init__(self, loan_id, borrower, lender, amount, due_date, balance=None):
        if amount <= 0:
            raise ValueError("Loan amount must be more than 0.")
        self.id = loan_id
        self.borrower = borrower
        self.lender = lender
        self.amount = amount
        self.due_date = due_date
        self._balance = amount if balance is None else balance
        self.payments = []
        borrower.add_loan(self)
        lender.add_loan(self)

    @property

    def balance(self):
        return self._balance

    def is_paid(self):
        return self._balance == 0
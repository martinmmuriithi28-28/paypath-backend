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

    def make_payment(self, payment_id, amount, date):
        if amount <= 0:
            raise ValueError("Payment must be more than 0.")
        if amount > self._balance:
            raise ValueError(f"Payment is more than the balance of {self._balance}.")
        payment = Payment(payment_id, self, amount, date)
        self.payments.append(payment)
        self._balance -= amount
        return payment
    
    def to_dict(self):
        return {
            "id": self.id,
            "borrower_id": self.borrower.id,
            "lender_id": self.lender.id,
            "amount": self.amount,
            "balance": self._balance,
            "due_date": self.due_date,
        }
    def __str__(self):
        return (f"Loan {self.id}: {self.lender.name} -> {self.borrower.name}, "
                f"KSh {self.amount}, balance {self._balance}")
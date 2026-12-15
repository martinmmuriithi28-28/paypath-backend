class Payment:
    def __init__(self, payment_id, loan, amount, date):
        self.id = payment_id
        self.loan = loan
        self.amount = amount
        self.date = date

    def to_dict(self):  
        return {
            "id": self.id,
            "loan_id": self.loan.id,
            "amount": self.amount,
            "date": self.date,
        }
    def __str__(self):
        return f"Payment {self.id}: KSh {self.amount} on {self.date}"
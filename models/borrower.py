from models.person import Person

class Borrower(Person):
    def __init__(self, person_id, name, phone):
        
        super().__init__(person_id, name, phone)
        
        self.loans = []

    def add_loan(self, loan):
        if loan not in self.loans:
            self.loans.append(loan)

    def total_owed(self):
        total = 0
        for loan in self.loans:
            total += loan.balance
        return total

    def __str__(self):
        return f"{super().__str__()} - {len(self.loans)} loan(s)"
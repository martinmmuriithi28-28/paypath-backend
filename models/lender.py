from models.person import Person


class Lender(Person):
    def __init__(self, person_id, name, phone):
        super().__init__(person_id, name, phone)
        self.loans = []

    def add_loan(self, loan):
        if loan not in self.loans:
            self.loans.append(loan)

    def total_lent(self):
        total = 0
        for loan in self.loans:
            total += loan.balance
        return total
    
    def get_borrowers(self):
        borrowers = []
        for loan in self.loans:
            if loan.borrower not in borrowers:
                borrowers.append(loan.borrower)
        return borrowers
    
    def __str__(self):
        return f"{super().__str__()} - {len(self.loans)} loan(s) given"
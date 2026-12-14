from models.person import Person

class Borrower(Person):
    def __init__(self, person_id, name, phone):
        
        super().__init__(person_id, name, phone)
        
        self.loans = []
class Person:
    def __init__(self, person_id, name, phone):
        self.id = person_id
        self.name = name
        self.phone = phone


    @property
    def name(self):
       
        return self._name

    @name.setter
    def name(self, value):
        
        if not value or not value.strip():
            raise ValueError("Name cannot be empty.")
        self._name = value.strip()
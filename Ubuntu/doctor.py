from person import person
from patient import patient

class Doctor(person):
    def __init__(self,name,age,speciality):
        super().__init__(name,age)
        self.speciality = speciality
    
    def treat(self,patient):
        return f"Dr. {self.name} is treating {patient.name} for {patient.ailment in {self.speciality}}" 
class person:
    def __init__(self,name,age):
        self.name = name # public attribute
        self._age = age #protected attribute
        
    def get_details(self):
        return f"Name: {self.name}, Age{self.age}"
    
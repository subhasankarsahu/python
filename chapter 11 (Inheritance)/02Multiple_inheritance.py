class Employee: # Base class or Parent class
    company = "ITC"
    name = "Default Name"
    def show(self):
        print(f"The name is {self.name} and the company is {self.company}")

class Coder:
    language = "Python"
    def printLanguages(self):
        print(f"Out of all langauges here is your language: {self.language}")

class Programmer(Employee, Coder): # Derived or child class
    company = "ITC Infotech"
    def showLanguage(self):
        print(f"The name is {self.company} and he is good at {self.language} language")

a = Employee()
b = Programmer()
 
b.show()
b.printLanguages()
b.showLanguage()
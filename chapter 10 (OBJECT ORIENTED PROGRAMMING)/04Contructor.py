class Employee:
    name = "Harry"
    language = "Py" # This is a class attribute
    salary = 120000

    def __init__(self): # This is called Dunder method which's automatically called 
        print("I am creating an object")

    def getInfo(self):
        print(f"the language is {self.language}. The salary is {self.salary}")

    @staticmethod
    def greet():
        print("Good Morning")

Harry = Employee()
Harry.language = "Javascript" # This is an object attribute

Harry.greet()
# Harry.getInfo()
Employee.getInfo(Harry)

Harry = Employee()
Harry.name = "Harry"
print(Harry.name, Harry.salary)
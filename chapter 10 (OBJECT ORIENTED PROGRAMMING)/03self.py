class Employee:
    name = "Harry"
    language = "Py" # This is a class attribute
    salary = 120000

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
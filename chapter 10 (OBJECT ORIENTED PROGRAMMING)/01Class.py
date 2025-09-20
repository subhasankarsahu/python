class Employee:
    name = "Harry"
    language = "Py" # This is a class attribute
    salary = 120000

Harry = Employee()
Harry.name = "Harry" # This is an object attribute
print(Harry.name, Harry.salary, Harry.language)

Rohan = Employee()
Rohan.name = "Rohan Roro Robinson"
print(Rohan.name, Rohan.salary, Rohan.language)

# Here name is object attribute and salary and language are class attributes as they directly belong to the class


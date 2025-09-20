class Employee:
    name = "Harry"
    language = "Py" # This is a class attribute
    salary = 120000

Harry = Employee()
Harry.language = "Javascript" # This is an object attribute
print(Harry.name, Harry.salary, Harry.language)

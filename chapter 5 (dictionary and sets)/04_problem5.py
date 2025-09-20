# create an empty dictionary. Allow 4 friends to enter their favorite language as value and use key as their names . assume that the names are unique

d = {}

name = input("Enter friend's name: ")
lang = input("Enter Language name: ")
d.update({name: lang})

name = input("Enter friend's name: ")
lang = input("Enter Language name: ")
d.update({name: lang})

name = input("Enter friend's name: ")
lang = input("Enter Language name: ")
d.update({name: lang})

name = input("Enter friend's name: ")
lang = input("Enter Language name: ")
d.update({name: lang})

print(d)
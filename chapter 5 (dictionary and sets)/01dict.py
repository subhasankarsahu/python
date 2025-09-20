d = {} # Empty dictionary
marks = {
    "Harry" : 100,
    "Shubham" : 56,
    "Rohan" : 23,
    0 : "Subha"
}

# print(marks.items())
# # print(marks.keys())
# marks.update({"Harry" : 99})
# print(marks.values())

print(marks.get("Harry2")) # Prints none
print(marks["Harry2"]) # Returns an error
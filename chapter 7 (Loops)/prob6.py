# Write a program to calculate the factorial of a given number using for loop. 

n = int(input("Enter the number you want the factorial of: "))
product = 1
for i in range(1, n+1):
    product = product * i

print(f"The factrial of {n} is {product}")
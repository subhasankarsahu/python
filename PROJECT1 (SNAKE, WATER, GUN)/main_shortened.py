import random
'''
1 for snake
-1 for water
0 for gun
'''
computer = random.choice([-1,0,1])
youstr = input("Enter your choice: ").lower()
youDict = {"s": 1, "w": -1, "g": 0}
reverseDict = {1 : "snake", -1 : "water", 0 : "gun"}
you = youDict[youstr]

print(f"You chose {reverseDict[you]}\nComputer chose {reverseDict[computer]}")

if(computer == you):
    print("DRAW!!!")
else:
    if((computer - you) == -1 or (computer - you) == 2):
        print("YOU LOSE!")
    else:
        print("YOU WIN!")    
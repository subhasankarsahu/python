p1 = "make a lot of money"
p2 = "buy me"
p3 = "subscribe"
p4 = "click this"

message = input("Enter your comment: ")

if((p1 in message) or (p2 in message) or (p3 in message) or (p4 in message) ):
    print("This is a spam comment")

else:
    print("thank you")

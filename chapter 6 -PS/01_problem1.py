#Write a program to find the greatest of four numbers entered by the user.

n1 = int(input(" enter your num. : "))
n2 = int(input(" enter your num. : "))
n3 = int(input(" enter your num. : "))
n4 = int(input(" enter your num. : "))

if(n1>=n2 and n1>=n2 and n1>=n4):
    print(n1, "is greatest of all numbers entered by user")
elif(n2>=n1 and n2>=n3 and n2>=n4):
    print(n2, "is greatest of all numbers entered by user")
elif(n3>=n1 and n3>=n2 and n3>n4):
    print(n3, "is greatest of all numbers entered by user")
elif(n4>=n1 and n4>=n2, n4>=n3):
    print(n4, "is greatest of all numbers entered by user")
else:
    print("you entered the same numbers")







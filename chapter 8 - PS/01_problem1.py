#1. Write a program using functions to find greatest of three numbers 
#number from user


a = int(input("enter a number "))
b = int(input("enter a number "))
c = int(input("enter a number "))

def greatnum():
    if (a>=b and a >=c):
        print (a)
    elif (b>=a and b>=c):
        print(b)
    elif (c>=a and c>=b):
        print(c)
    

greatnum()


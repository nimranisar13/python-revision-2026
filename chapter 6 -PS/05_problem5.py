#5. Write a program which finds out whether a given name is present in a list or not.


name = input("enter your name: ")

list = ["Nimra" , "Ali", "Sara", "Anum", "Nadia", "Palinsu", "Laila", "Mubashra",
"shaila"]

if(name in list):
    print("your name is registered.")
else:
    print("you are not registered with us.")
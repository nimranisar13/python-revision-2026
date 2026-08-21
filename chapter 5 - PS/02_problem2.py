# Write a program to input eight numbers from the user and display all the unique numbers
#(once).

num1 = input("Enter a numbers: ")

num2 = input("Enter a numbers: ")

num3 = input("Enter a numbers: ")

num4 = input("Enter a numbers: ")

num5 = input("Enter a numbers: ")

num6 = input("Enter a numbers: ")

num7 = input("Enter a numbers: ")

num8 = input("Enter a numbers: ")
number = num1, num2, num3, num4, num5, num6, num7 , num8

print(set(number))

#another way to solve this problem is : by taking a num set

s = set()

n = int(input("enter a num:"))
s.add(n)
n = int(input("enter a nu: "))
s.add(n)
n = int(input("enter a nu: "))
s.add(n)
n = int(input("enter a nu: "))
s.add(n)
n = int(input("enter a num: "))
s.add(n)
n = int(input("enter a nu: "))
s.add(n)
n = int(input("enter a nu: "))
s.add(n)
n = int(input("enter a nu:  "))
s.add(n)

print(s)
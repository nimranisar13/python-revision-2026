# 4. Write a program to find whether a given number is prime or not.

num = int(input("enter your  number: "))


for n in range(2, num):
    if(num%n) == 0:
        print( num, " is not prime.")
        break
else:
    print(num, " is a prime num.")



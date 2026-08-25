#1. Write a program to print multiplication table of a given number using for loop.

n = (int(input("enter you number for the table you want :")))
for i in range(0, 11 ):
   
    print(n, "x ", i ," = ", n*i)
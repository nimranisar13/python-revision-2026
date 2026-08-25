#6. Write a program to calculate the factorial of a given number using for loop

#5! =5x4x3x2x1 = 120
#  5x4 = 20
#  20x3 = 60
#  60x2 = 120
#  120x1 = 120
#0! = 1


n =int(input("Enter a number: "))
product = 1

for i in range (1, n+1):
    product *= i
print("the factorial of",n,"is" , product)

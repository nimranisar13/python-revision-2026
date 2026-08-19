# a = input("Enter a first value: ") #input function is used to take input from the user and store it in a variable. The input function always returns a string, so if you want to perform mathematical operations on the input, you may need to convert it to an appropriate data type (e.g., int or float) using type conversion functions like int() or float().
# b= input("Enter  a second value: ") # inverted comma shows that the 

# print ("The first value is: " , a)
# print ("The second value is: " , b)

# print("The sum of the two values is: " , a + b ) #its add two number as a string 

#but if i want to add two number as a integer then i have to convert it into integer using int() function
 # for that
 # 2 ways are there to convert string into integer
  # ist is convert it into integer using int() function and then add it
  # 2nd convert i the print statement like this print(int(a) + int(b)) and then it will add two number as a integer
  # i can add int(input("Enter a first value: ")) , next line int(input("Enter a second value: ")) and then it will add two number as a integer

a = int(input("enter the ist number : "))
b = int(input("enter the 2nd number : "))
print ("The first value is: " , a)
print ("The second value is: " , b)

print("The sum of the two values is: " , a + b ) 
  
#Arithmatic Operators
a = 10
b = 5
c = a + b

print ("Addition:", c)
 #assignment operators  

a = 14-3 # assign 14-3 in a

print (a)

b = 3

b += 2 # b = b + 2  increment operator , increment the value of b by 2
print (b)
b -=1 # b = b - 1 decrement operator , decrement the value of b by 1
print (b)

b /= 2 # b = b / 2 division operator , divide the value of b by 2
print (b)

#comparison operators give only true or false values
# comparison operators are used to compare two values and return a boolean result (True or False). Here are some common comparison operators in Python: == , <= , >= , != 

a = 10
b = 5

print (a == b) # equal to
print (a != b) # not equal to
print (a < b) # less than
print (a > b) # greater than
print (a <= b) # less than or equal to
print (a >= b) # greater than or equal to

d = 5>=5 # 5 is greater than or equal to 5

print (d) # true because 5 is equal to 5

# != this sign shows not equal to , it returns true or false if the values are not equal and false if they are equal
e = 5 != 6 # true because 5 is not equal to 6
print (e)


# logical operators are used to combine conditional statements and return a boolean result (True or False). The three main logical operators in Python are: and , or , not
f = True or False # true because at least one of the conditions is true
print (f) # if 1 of the table is true then anwer is true.


# truth table of "or" operator
print ("True or False is " , True or False) # true
print ("True or True is " , True or True) # true
print ("False or False is " , False or False) # false
print ("False or True is " , False or True) # true

# truth table of "and" operator
print ("True and False is " , True and False) # false
print ("True and True is " , True and True) # true 
print ("False and False is " , False and False) # false
print ("False and True is " , False and True) # false


# not operator is used to reverse the boolean value of a condition. If the condition is True, applying the not operator will make it False, and vice versa.
print (not(True)) # false because not operator reverses the boolean value

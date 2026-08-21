#Create an empty dictionary. Allow 4 friends to enter their favorite language as value and
#use key as their names. Assume that the names are unique



f_l = {}

f1 = input("ist enter your name : ")
l1= input("enter you favorite language: ")
f_l[f1]= l1

f2 = input("ist enter your name : ")
l2= input("enter you favorite language: ")
f_l[f2]= l2

f3 = input("ist enter your name : ")
l3= input("enter you favorite language: ")
f_l[f3]= l3

f4 = input("ist enter your name : ")
l4= input("enter you favorite language: ")
f_l[f4]= l4

print(f_l)

#another way is :

f_l = {}
f1 = input("ist enter your name : ")
l1= input("enter you favorite language: ")
f_l.update({f1 : l1})

f2 = input("ist enter your name : ")
l2= input("enter you favorite language: ")
f_l.update({f2 : l2})

f3 = input("ist enter your name : ")
l3= input("enter you favorite language: ")
f_l.update({f3 : l3})

f4 = input("ist enter your name : ")
l4= input("enter you favorite language: ")
f_l.update({f4 : l4})

print(f_l)

# Question 7:
#If the names of 2 friends are same; what will happen to the program in problem 6?
# last value of the "key" is considered which entered later  (the vales entered later will be updated , when key is same)


# Question 8:
#  If languages of two friends are same; what will happen to the program in problem 6?
# same values of diff key is possible
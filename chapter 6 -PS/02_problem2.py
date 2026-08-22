# ## Write a program to find out whether a student has passed or failed if it requires a total of
# 40% and at least 33% in each subject to pass. Assume 3 subjects and take marks as an
# input from the user.

s1 = int(input("enter your english subject numbers: "))
s2 = int(input("enter your urdu subject numbers: "))
s3 = int(input("enter your math subject numbers: "))

total = s1+s2+s3

a= total/300*100


if(a>= 40 and s1 >= 33 and s2>= 33 and s3 >= 33):
    print("you are passed the exam")
else:
    print("you have failed the exam")
#if elif elif else ladder


user = int(input("enter you age: "))

if(user>=18):
    print("you are above age of consent.")
    print("good for you.")
elif(user<0):
    print("you entered invalid age.")
elif(user==0):
    print("you entered 0 as an age.")

else:
    print("you are below the age of consent.")

print("end of program") 



#  Write a program to print yes when the age entered by the user is greater than or equal to 18

age = int(input("enter you age: "))
if(user>=18):
    print("yes")
else:
    print("no")


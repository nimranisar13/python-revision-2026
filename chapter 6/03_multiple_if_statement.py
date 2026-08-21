

user = int(input("enter you age: "))

#if Statment no. 1

if (user%2==0):
    print(user , "age is in even number.")
#end of if Statment no. 1

# if Statment no. 2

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
# end of if Statment no. 2
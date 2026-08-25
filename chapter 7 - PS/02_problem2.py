#Write a program to greet all the person names stored in a list ‘lʼ and which starts with S.

list = ["Harry", "Soham", "Sachin", "Rahul"]

# for i in list:
#     if(i==list[0]):
#         continue

#     print("Hi, ", i, "! Hope you are enjoying your time here.")


#proper way to do this is

for name in list:
    if(name.startswith("S")):
        print("hello", name)

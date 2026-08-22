#7. . Write a program to find out whether a given post is talking about “Harry” or not.


post = input("Enter your post: ")

if("Harry".lower() in post.lower()):
    print("they are talking about harry")
else:
    print("they are not talking about harry")
# #. A spam comment is defined as a text containing following keywords: “Make a lot of
# money”, “buy now”, “subscribe this”, “click this”. Write a program to detect these spams

p1 = "Make a lot of money"
p2 = "buy now"
p3 = "subscribe this"
p4 = "click this"

comment = input("enter your comments about this video: ")

if ((p1 in comment) or (p2 in comment) or (3 in comment)):
    print("this comment is a spam")
else:
    print("this comment is not spam")

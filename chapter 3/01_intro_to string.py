#indexing and slicing of a string
# indexing always start from 0, 1, 2, 3...
# and its also to backward like ...., -3, -2, -1
name = "Nimra   Ali"
# so    01234 for "Nimra" & -3-2-1 for ALi
nameshort = name[4] #to get index 
n = name[0:4] # start index from 0 all the wat to 2 (excluding 4)
# [0:3] 3rd index word is not included in slicing
print(n)

character1 = name[2]  

print(character1)

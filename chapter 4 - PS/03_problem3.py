#Check that a tuple type cannot be changed, in python.

data = ('asda', 32, 3442.5)

print(type(data)) 
#output = <class 'tuple'>

data[0] = 'morison' 
#output = TypeError: 'tuple' object does not support item assignment
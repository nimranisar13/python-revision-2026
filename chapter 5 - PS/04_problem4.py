#4. What will be the length of following set s:
# s= set()
# s.add(20)
# s.add(20.0)
# s.add('20')

#s = {} , my answer is 20, 20.0 ,'20'

s= set()
s.add(20)
s.add(20.0) # if is 20.0 it consider as 20, but if its 20.4  then it comes in set
s.add('20')

print(s)
print(len(s))
#output = {'20', 20} 
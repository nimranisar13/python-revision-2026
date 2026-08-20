# list using genes 
#lists are mutable means changes stays on further steps

genes = ["BRCA1", "TP53", "EGFR", "MYC" ]
print(genes[2])
output = EGFR


#unlike string , you can change list values
genes[2] = "BTAY" #add new item in the list at index 2
print(genes[2]) #add new 
#output = BTAY


print(genes) # new list have "BTAY " at the location 2
#output = ['BRCA1', 'TP53', 'BTAY', 'MYC']


#slicing is same as string
print(genes[1:4])
#output = ['TP53', 'BTAY', 'MYC']



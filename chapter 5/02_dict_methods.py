# Methods of dictionaries

marks = {'nimra' : 321,
         'ali' : 322,
         'anum' : 312,
          0 : 'dure' }

print(marks.items())
#output = dict_items([('nimra', 321), ('ali', 322), ('anum', 312), (0, 'dure')])

print(marks.keys())
#output = dict_keys(['nimra', 'ali', 'anum', 0])

print(marks.values())
#output = dict_values([321, 322, 312, 'dure'])

marks.update({'nimra' : 3443, 'timmy' : 211, 'tom': 3211})
print(marks)
#output ={'nimra': 3443, 'ali': 322, 'anum': 312, 0: 'dure', 'timmy': 211, 'tom': 3211} 


print(marks.get('tom')) # output = 3211


print(marks['tom']) # output = 3211

#but if i put a name which is not available in the list then 
 # get commard give none and 25 line command give error

print(marks.get('tom1')) 
#output = none


#print(marks['tom1'])
#output = return an error


# another example from bioinfo

gene = {
    "name": "BRCA1",
    "organism": "Homo sapiens",
    "length": 81189,
    "chromosome": "17",
    "chromosome": "17q21",
    "protein" : "Breast cancer type 1 susceptibility protein"
}

gene.pop("protein")
print(gene)
# output ={'name': 'BRCA1', 'organism': 'Homo sapiens', 'length': 81189, 'chromosome': '17q21'}


print(gene.popitem()) #it remove the last item in the dictionary
#output = ('chromosome', '17q21')
print(gene)
#output = {'name': 'BRCA1', 'organism': 'Homo sapiens', 'length': 81189}


print(len(gene))
#output = 3

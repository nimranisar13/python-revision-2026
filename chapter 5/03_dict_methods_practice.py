
# dic method practice
#Questions :
# 1. Try to do these yourself:
# 2. Print the value of "gene" using .get().
# 3. Print all keys.
# 4. Print all values.
# 5. Print every key and value using .items().
# 6. Add "sequence_length": 19149 using .update().
# 7. Remove "function" using .pop().
# 8. Make a copy of the dictionary.
# 9. Add a "protein" key using .setdefault().


dna_info = {'gene' : "TP53",
            'organism' : "Homo sepiens",
             "chromosome" : "17" ,
              'function' : 'tumor suppression' }


1.
print(dna_info.get('gene'))
#output = TP53

#2.
print(dna_info.keys())
#output = dict_keys(['gene', 'organism', 'chromosome', 'function'])

#3.
print(dna_info.values())
#output = dict_values(['TP53', 'Homo sepiens', '17', 'tumor suppression'])

#4.
print(dna_info.items())
#output = dict_items([('gene', 'TP53'), ('organism', 'Homo sepiens'), ('chromosome', '17'), ('function', 'tumor suppression')])

#5.
dna_info.update({'sequence_length' : '19149' })
print (dna_info)
#output = {'gene': 'TP53', 'organism': 'Homo sepiens', 'chromosome': '17', 'function': 'tumor suppression', 'sequence_length': '19149'}

#6.
dna_info.pop('function')
print(dna_info)
#output = {'gene': 'TP53', 'organism': 'Homo sepiens', 'chromosome': '17', 'sequence_length': '19149'}

#7.
new_dna_info = dna_info.copy()
print(new_dna_info)
#output = {'gene': 'TP53', 'organism': 'Homo sepiens', 'chromosome': '17', 'sequence_length': '19149'}

#8.
new_dna_info.setdefault('protein' , 'p53') #we put , in between the key and value
print(new_dna_info)
#output = osome': '17', 'sequence_length': '19149', 'protein': 'p53'}
#set methods
#sets are unordered
#sets are unindexed
#there is no way to change item in sets
# sets cannot contain duplicate item.
 
genes = {"BRCA1", "TP53", "EGFR"}

print(type(genes))
#output = class set

genes.add('p53')
print(genes)
#output = {'p53', 'BRCA1', 'EGFR', 'TP53'}

print(len(genes))
#output = 4


genes.remove('p53')
print(genes)
#output = {'BRCA1', 'TP53', 'EGFR'}

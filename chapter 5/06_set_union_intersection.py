#Sets union and intersection

patient_1 = {"BRCA1", "TP53", "EGFR", 'p53'}
patient_2 = {"TP53", "MYC", "KRAS", 'p53'}


#combine sets
all_genes = patient_1.union(patient_2)
print(all_genes)
#output = {'EGFR', 'KRAS', 'p53', 'MYC', 'TP53', 'BRCA1'}


#find common items
all_genes1 = patient_1.intersection(patient_2)
print(all_genes1)
#output = {'p53', 'TP53'}


#find unique items
d = patient_1.difference(patient_2)
print(d)
#output = {'BRCA1', 'EGFR'}

#another example

#issubset()
imp_genes = {'BRCA1', 'TP53'}
all_genes = {'BRCA1', 'TP53', 'EGFR', 'MYC'}
print(imp_genes.issubset(all_genes))
#output = True
#reason = Practice: Check whether one set is completely contained in another.

#issuperset()
print(all_genes.issuperset(imp_genes))
#output = True
#reason :all the genes present in imp_gene set present in the all_gene set




#practice challenge

#Questions are:
# 1. All unique genes from both datasets.
# 2. Common genes.
# 3. Genes only in dataset_1.
# 4. Genes only in dataset_2.
# 5. Genes that are not common between the datasets.
# 6. Add "ALK" to dataset_1.
# 7. Safely remove "MYC" from dataset_1.


dataset_1 = {"BRCA1", "TP53", "EGFR", "MYC"}
dataset_2 = {"TP53", "EGFR", "KRAS", "BRAF"}

#1.
d = dataset_1.union(dataset_2)
print(d)
#{'KRAS', 'BRAF', 'EGFR', 'BRCA1', 'MYC', 'TP53'}


#2. 
print(dataset_1.intersection(dataset_2))
#output = {'TP53', 'EGFR'}


#3.
print(dataset_1.difference(dataset_2))
#output = {'MYC', 'BRCA1'}

#4.
print(dataset_2.difference(dataset_1))
#output = {'KRAS', 'BRAF'}

#5.
print(dataset_1.symmetric_difference(dataset_2))
#output = {'KRAS', 'BRAF', 'BRCA1', 'MYC'}

#6.
dataset_1.add("ALk")
print(dataset_1)
#output = {'EGFR', 'BRCA1', 'MYC', 'TP53', 'ALk'}

#7.
dataset_1.discard("MYC")
print(dataset_1)
#output = {'EGFR', 'BRCA1', 'TP53', 'ALk'}

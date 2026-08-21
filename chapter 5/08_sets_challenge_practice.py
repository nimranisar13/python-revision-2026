#challenge pratice 2




sample_A = {"TP53", "BRCA1", "EGFR", "KRAS", "MYC"}
sample_B = {"TP53", "EGFR", "BRAF", "PIK3CA", "MYC"}
sample_C = {"BRCA1", "TP53", "ALK", "MYC"}

#Questions

#1. Find all unique genes present in sample_A and sample_B.
print(sample_A.union(sample_B))
#output = {'BRAF', 'PIK3CA', 'BRCA1', 'EGFR', 'MYC', 'KRAS', 'TP53'}

# 2. Find the genes common to sample_A and sample_B.
print(sample_A.intersection(sample_B))
#output = {'TP53', 'MYC', 'EGFR'}


# 3. Find genes that are present in sample_A but not in sample_B.
print(sample_A.difference(sample_B))
#output = {'KRAS', 'BRCA1'}


# 4. Find genes that are present in sample_B but not in sample_A.
print(sample_B.difference(sample_A))
#output = {'BRAF', 'PIK3CA'}


# 5. Find genes that are present in either sample_A or sample_B, but not in both.
print(sample_A.symmetric_difference(sample_B))
#output = {'PIK3CA', 'BRAF', 'BRCA1', 'KRAS'}


# 6. Find the genes common to all three samples: sample_A, sample_B, and sample_C.
print(sample_A.intersection(sample_B).intersection(sample_C))
#output = {'TP53', 'MYC'}


# 7. Check whether all genes in sample_C are also present in sample_A.
print(sample_C.issubset(sample_A))
#output = False


# 8. Add "ALK" and "PTEN" to sample_A using one method.
sample_A.update(["ALK" , "PTEN"])
print(sample_A)
#output = {'BRCA1', 'PTEN', 'TP53', 'EGFR', 'ALK', 'KRAS', 'MYC'}


# 9. Safely remove "KRAS" from sample_A.
sample_A.discard("KRAS")
print(sample_A)
#output = {'BRCA1', 'ALK', 'EGFR', 'PTEN', 'MYC', 'TP53'}


# 10. Remove all duplicate gene names from this list by converting it to a set:
#genes = ["TP53", "BRCA1", "TP53", "EGFR", "BRCA1", "MYC"]

genes = ["TP53", "BRCA1", "TP53", "EGFR", "BRCA1", "MYC"]
unique_genes = set(genes)
print(unique_genes)
#output = {'BRCA1', 'TP53', 'MYC', 'EGFR'}
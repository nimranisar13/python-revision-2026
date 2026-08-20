# Methods of tuple
# immutable
gene_location = ("BRCA1", "chr17", 43044295, "BRCA1", 43170245)

print (gene_location)
#('BRCA1', 'chr17', 43044295, 'BRCA1', 43170245)



# to count the specific index
gl = gene_location.count('chr17') # it shows the index of specific item of tuple
print(gl)
# output = 1

#to get the index of specific item in list
gli = gene_location.index('BRCA1')
print(gli)
# output = 0 becuse it check only the ist place if it find its does check further, eventhough its present there.

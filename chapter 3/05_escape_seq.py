#using Escape in sequence
a = "ATTTAGATTTAGGCCCA\nTAGCCT\tAAA" #\n used to move the next part in next line and \t add the 1 tab space in the sequence
print (a)
'''output = ATTTAGATTTAGGCCCA
            TAGCCT  AAA'''



#\" and \' — Quotes inside strings
gene = "The gene is called \"BRCA1\""

print(gene)
#output = The gene is called "BRCA1"







#if you wanna change sequence into codon \" in the start and end of codon
b = "\"ATT\"TAG\"ATT\"TAG\"GCC\"AGC\"CTA\"AAT\""   
print(b)
#output = "ATT"TAG"ATT"TAG"GCC"AGC"CTA"AAT"

#Useful when working with Windows paths:
#Python needs \\ because a single \ starts an escape sequence.
path = "D:\\Bioinformatics\\Sequences\\dna.txt"

print(path) 
#output = D:\Bioinformatics\Sequences\dna.txt

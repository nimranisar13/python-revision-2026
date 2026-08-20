#Functions to find lenght and start and end of String
#this code help in finding Stop, start codons in the sequence and it finds the lenght of the sequesnce
#find  how much GC content and also add it
# change DNA sequence to RNA by replacing
# to split and join the sequence


DNA = "ATTTAGGCCC"

print(len(DNA)) # it prints the lenght of DNA sequence
# output = 10

# to check how much G and C content in the sequence
print(DNA.count("G")) #it counts G in sequence
# output = 2
print(DNA.count("C")) #it count C in the requence
# output = 3

#to count the GC content and add 1, we use this code
sequence = DNA.count("G") + DNA.count("C") 
print(sequence)
#output = 5 , 3 "G" and 2 "C" is equal to 5

print(DNA.endswith("CCC")) # it tells either this string end with CCC if yes then true otherwise false 

#output = true
print(DNA.startswith("ATG")) #to check for start codon

#output = False
# To replace A with U , converting DNA sequence into RNA
RNA = DNA.replace("T" , "U")
print(RNA)


DNAs2 = "attagc"
print(DNAs2.upper()) #this converts the sequence in upper letter
#output = ATTAGC
print(DNAs2.replace("attagc" , "AUUAGC")) # it change into capital and replace too

#ATG is start codon if i wanna search it in the sequence and wanna know its position
 
DNAs3 = "ATTTATGTTAGGACCTAA"
print(DNAs3.find("ATG"))
#output = 4 because ATG starts from 4th index
 
 
 # "in" operator is also to use find some part in the DNA string
print("TAG" in DNAs3) # we use this to find the Start and Stop codon in the sequence
#output = true


print(DNAs3.startswith("ATG"))
#output = False
print(DNAs3.endswith("TAA"))
#output = true

#reverse a sequence
print(DNAs3[::-1]) 
#output = AATCCAGGATTGTATTTA

dna = ">ATTAA\nATTAAT" # /n used to split the sequence and 2nd part in the next line
print(dna.strip())   
#        ATTAAT

# if you want to split the DNA sequence in codons just add space in 3 codons in a string
dna2 = "ATT AAT TAA GCT"
print(dna2.split())
#output = ['ATT', 'AAT', 'TAA', 'GCT']

#if you wanna join the DNA fragments then use 
dna3 = ("ATTAAGC", "GCCCAAT", "TAATAA", "GCT")
print("".join(dna3))  # inverted commas shows that which part need to join and variable go inside the ().
#output = ATTAAGCGCCCAATTAATAAGCT

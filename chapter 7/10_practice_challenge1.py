#1. DNA = "ATGCGTACCGTA"
#Count how many times A appears.

DNA = "ATGCGTACCGTA"
a_count = 0
for base in DNA:
    if(base == "A"):
        a_count +=1
print(a_count)

# output = 3


#2. Print only G and C nucleotides from a DNA sequence.

DNA = "ATGCGTACCGTA"

for base in DNA:
    if(base == "G" or base == "C"):
        print(base)
    i=+1

# output = G
# C
# G
# C
# C
# G
#3. You have 5 DNA sequences.
#Use a loop to print the sequence with its length.


sequences = [
    "ATGCGT",
    "GCGCAA",
    "ATATATAT",
    "GGCCGG"
]

for seq in sequences:
    print(seq, "Length" , len(seq)) 

# output = ATGCGT Length 6
# GCGCAA Length 6
# ATATATAT Length 8
# GGCCGG Length 6

#4. Count A, T, G, and C separately using a loop.
DNA = "ATTGCGCCTACCGTA"

a_count = 0
t_count = 0
g_count = 0
c_count = 0
for base in DNA:
    if(base == "A"):
        a_count = a_count +1
    if(base == "T"):
            t_count = t_count +1
    if(base == "G"):
            g_count = g_count +1
    if(base == "C"):
            c_count = c_count +1
print("A nuclueotides in DNA is: " , a_count)
print("T nuclueotides in DNA is: ", t_count)
print("G nuclueotides in DNA is: ", g_count)
print("C nuclueotides in DNA is: ", c_count)

# output = A nuclueotides in DNA is:  3
# T nuclueotides in DNA is:  4
# G nuclueotides in DNA is:  3
# C nuclueotides in DNA is:  5

#5.    Calculate the GC content of 5 DNA sequences using a loop.

sequences = [
    "ATGCGT",
    "GCGCAA",
    "ATATATAT",
    "GGCCGG"]


for seq in sequences:
    gc_count = 0

    for base in seq:
        if(base == "G" or base == "C"):
            gc_count +=1

    gc_content = (gc_count/len(seq)) * 100
    print(seq, "GC content :" , gc_content, "%")

# output = ATGCGT GC content : 50.0 %
# GCGCAA GC content : 66.66666666666666 %
# ATATATAT GC content : 0.0 %
# GGCCGG GC content : 100.0 %


#6. Find all ATG start codons and print their positions.

DNA = "ATGCGTATGCCGTA"

for i in range(0 , len(DNA)):
    codon  = DNA[i:i+3]

    if codon == "ATG":
         print("start codon position is: ", i)




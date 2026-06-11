dna = input("Enter DNA : ").upper()
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
print("!!! DNA REPORT !!!")
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
valid = True

for base in dna:
    if base not in "ATGC":
        valid = False
        break

if valid :
    print(dna, " :  valid DNA sequence")

else:
    print(dna,"not a valid dna , no report generation")

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
# REVERSE DNA SEQUENCE GENERATION

print("Reverse DNA :  " ,dna[::-1],)

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

# ATGC COUNT , AT / GC CONTENT CALCULATION

a = g = t = c = 0

for base in dna :
    if base == "A":
        a += 1
    if base == "G":
      g += 1
    if base == "T":
        t += 1
    if base == "C":
        c += 1

print("A : ",a)
print("T : ",t)
print("G : ",g)
print("C : ",c)

gccontent = (g+c)/(a+g+t+c)*100 
atcontent = 100-gccontent

print("GC Content : ", gccontent , "%")
print("AT Content : ",atcontent, "%")

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
# COMPLIMENTARY SEQUENCE GENERATION
comp = ""

for base in dna :
    if base == "A":
        comp += "T"
    if base == "T":
        comp == "A"
    if base == "G":
        comp += "C"
    if base == "C":
        comp += "G"

print ("Complimentary DNA Sequence :"  ,  comp)
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

# reverse complimentary conversion
revcomp = comp[::-1]
print("Reverse Complimentary Sequence : ", revcomp)

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
# DNA TO RNA CONVERSION
rna = dna.replace("T","U")

print("Conversion To RNA : ", rna)

# DNA TO PROTEIN CONVERSION


print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

protein = " "

for i in range(0, len(dna), 3):

    codon = dna[i:i+3]

    if codon == "ATG":
        protein = protein + "M"

    elif codon == "GCC":
        protein = protein + "A"

    elif codon == "ATT":
        protein = protein + "I"

    elif codon == "TTT":
        protein = protein + "F"

    elif codon == "TAA" or codon == "TAG" or codon == "TGA":

        break

    else:
        protein = protein + "?"

print("Protein sequence:", protein)

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

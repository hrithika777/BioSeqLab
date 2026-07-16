from analysis.codon_table import CODON_TABLE

def translate(rna):
    protein = ""

    for i in range(0, len(rna), 3):

        codon = rna[i:i+3]

        if len(codon) < 3:
            break
        amino_acid = CODON_TABLE.get(codon)

        if amino_acid == "*":
            break
        elif amino_acid is None:
            break

        protein += amino_acid
    return protein

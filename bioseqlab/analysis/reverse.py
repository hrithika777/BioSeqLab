def reverse_complement(sequence):

    complement = ""

    for nucleotide in sequence:

        if nucleotide == "A":
            complement += "T"

        elif nucleotide == "T":
            complement += "A"

        elif nucleotide == "C":
            complement += "G"

        elif nucleotide == "G":
            complement += "C"

    return complement[::-1]

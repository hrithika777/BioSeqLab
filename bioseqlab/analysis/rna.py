def transcribe(sequence):
    rna = ""
    
    for nucleotide in sequence:

        if nucleotide == "T":
            rna += "U"
        else:
            rna += nucleotide

    return rna

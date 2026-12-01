def nucleotide_count(sequence):
    A = 0
    T = 0
    G = 0
    C = 0
    for nucleotide in sequence:
        if nucleotide == "A":
            A += 1
        elif nucleotide == "T":
            T += 1
        elif nucleotide == "G":
            G += 1
        elif nucleotide == "C":
            C += 1
    return {
        'A': A,
        'T': T,
        'G': G,
        'C': C
    } 
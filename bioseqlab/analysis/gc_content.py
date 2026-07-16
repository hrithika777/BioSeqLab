def gc_content(sequence):
    g_count = 0
    c_count = 0

    length = len(sequence)
    for nucleotide in sequence:

        if nucleotide == "G":
            g_count += 1

        elif nucleotide == "C":
            c_count += 1

    gc_percentage = (g_count + c_count) * 100 / length

    return gc_percentage
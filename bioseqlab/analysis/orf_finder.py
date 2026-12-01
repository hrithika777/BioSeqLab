def find_orfs(sequence):
    sequence = sequence.strip().upper()
    orfs = []

    stop_codons = ["TAA", "TAG", "TGA"]

    for i in range(len(sequence) - 2):

        # Look for a start codon
        if sequence[i:i+3] == "ATG":

            # Read in the same reading frame
            for j in range(i + 3, len(sequence) - 2, 3):

                codon = sequence[j:j+3]

                if codon in stop_codons:

                    orfs.append({
                        "start": i,
                        "end": j + 3,
                        "sequence": sequence[i:j+3]
                    })

                    # Stop at the first stop codon for this ORF
                    break

    return orfs
def parse_fasta(uploaded_file):
    pairs = []
    current_header = ""
    current_sequence = ""
    for line in uploaded_file:
        line = line.decode("utf-8").strip() #for reading every letter
        if line.startswith(">"):

            if current_header != "":
                pairs.append({
                    "header": current_header,
                    "sequence": current_sequence
                })

            current_header = line[1:]
            current_sequence = ""

        else:
            current_sequence += line
        


    if current_header != "":
        pairs.append({
            "header": current_header,
            "sequence": current_sequence
        })

    return pairs



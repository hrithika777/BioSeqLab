import streamlit as st
from analysis.parser import parse_fasta
from analysis.gc_content import gc_content
from analysis.reverse import reverse_complement
from analysis.rna import transcribe
from analysis.translation import translate
from analysis.nucleotide_count import nucleotide_count
import matplotlib.pyplot as plt
from analysis.orf_finder import find_orfs

st.set_page_config(
    page_title="BioSeqLab",
    page_icon="🧬",
    layout="wide"
)

st.title("🧬 BioSeqLab")

st.write(
    """
    Welcome to **BioSeqLab**!

    Upload a DNA sequence in FASTA format to analyze:
    - 🧬 Sequence Length
    - 🟢 GC Content
    - 🔄 Reverse Complement
    - 🧪 DNA → RNA Transcription
    - 🧫 RNA → Protein Translation
    """
)

st.sidebar.title("Analysis")

show_length = st.sidebar.checkbox("Sequence Length", value=True)
show_gc = st.sidebar.checkbox("GC Content", value=True)
show_reverse = st.sidebar.checkbox("Reverse Complement", value=True)
show_rna = st.sidebar.checkbox("RNA Transcription", value=True)
show_protein = st.sidebar.checkbox("Protein Translation", value=True)
show_nucleotide = st.sidebar.checkbox("Nucleotide Count", value=True)
show_orfs = st.sidebar.checkbox("Open Reading Frames", value=True)

uploaded_file = st.file_uploader(
    "Choose a FASTA file",
    type=["fasta", "fa", "txt"]
)

if uploaded_file is not None:

    pairs = parse_fasta(uploaded_file)
    st.write(pairs)

    for pair in pairs:

        st.subheader(pair["header"])

        if show_length:
            length = len(pair["sequence"])
            st.write(f"**Length:** {length} bp")

        st.write("**Sequence:**")
        st.code(pair["sequence"])

        if show_gc:
            gc = gc_content(pair["sequence"])
            st.write(f"**GC Content:** {gc:.2f}%")
            st.progress(gc/100)
            

        if show_nucleotide:
            counts = nucleotide_count(pair["sequence"])
            st.write("**Nucleotide Counts:**")

            st.write(f"A: {counts['A']}")
            st.write(f"T: {counts['T']}")
            st.write(f"G: {counts['G']}")
            st.write(f"C: {counts['C']}")

            labels = ["A", "T", "G", "C"]

            values = [
                counts["A"],
                counts["T"],
                counts["G"],
                counts["C"]
            ]
            fig, ax = plt.subplots(figsize=(4, 3))     
            ax.bar(
                labels,
                values,
                color=["#4CAF50", "#F44336", "#FFC107", "#2196F3"]
            )
            ax.grid(axis="y", linestyle="--", alpha=0.4)
            ax.set_title("Nucleotide Composition")
            ax.set_xlabel("Nucleotide")
            ax.set_ylabel("Count")
            st.pyplot(fig)

        if show_reverse:
            reverse = reverse_complement(pair["sequence"])
            st.write("**Reverse Complement:**")
            st.code(reverse)
        if show_rna:
            rna = transcribe(pair["sequence"])
            st.write("**RNA:**")
            st.code(rna)

        if show_protein:
            protein = translate(rna)
            st.write("**Protein:**")
            st.code(protein)
            
        if show_orfs:
            orfs = find_orfs(pair["sequence"])
            st.write("**Open Reading Frames (ORFs):**")
            st.write(orfs)
            if orfs:
                for idx, orf in enumerate(orfs):
                    st.write(f"**ORF {idx + 1}**")
                    st.write(f"Start: {orf['start'] + 1}")
                    st.write(f"End: {orf['end']}")
                    st.write(f"Sequence: {orf['sequence']}")
                    st.divider()
                else:
                    st.write("No ORFs found.")

        st.divider()
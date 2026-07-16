import streamlit as st
from analysis.parser import parse_fasta
from analysis.gc_content import gc_content
from analysis.reverse import reverse_complement
from analysis.rna import transcribe
from analysis.translation import translate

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

        st.divider()
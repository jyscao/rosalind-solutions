def parse_fasta(fasta, load_as_dict=False, single_str=False):
    labeled_segs, seg_id, curr_seg = {}, None, ""

    for line in fasta.strip().split("\n") + [">"]:
        if line.startswith(">"):
            if seg_id:
                labeled_segs[seg_id] = curr_seg
            seg_id, curr_seg = line[1:], ""
        else:
            curr_seg += line

    # NOTE: (load_as_dict and single_str) case is not properly handled
    return (labeled_segs if load_as_dict else
            list(labeled_segs.values())[0] if single_str else
            labeled_segs.values())


def transcribe_dna(dna):
    return "".join("U" if c == "T" else c for c in dna)


codon_table = {
    "UUU": "F", "CUU": "L", "AUU": "I", "GUU": "V", "UUC": "F", "CUC": "L", "AUC": "I", "GUC": "V", "UUA": "L", "CUA": "L", "AUA": "I", "GUA": "V", "UUG": "L", "CUG": "L", "AUG": "M", "GUG": "V",
    "UCU": "S", "CCU": "P", "ACU": "T", "GCU": "A", "UCC": "S", "CCC": "P", "ACC": "T", "GCC": "A", "UCA": "S", "CCA": "P", "ACA": "T", "GCA": "A", "UCG": "S", "CCG": "P", "ACG": "T", "GCG": "A",
    "UAU": "Y", "CAU": "H", "AAU": "N", "GAU": "D", "UAC": "Y", "CAC": "H", "AAC": "N", "GAC": "D", "UAA": "Stop", "CAA": "Q", "AAA": "K", "GAA": "E", "UAG": "Stop", "CAG": "Q", "AAG": "K", "GAG": "E",
    "UGU": "C", "CGU": "R", "AGU": "S", "GGU": "G", "UGC": "C", "CGC": "R", "AGC": "S", "GGC": "G", "UGA": "Stop", "CGA": "R", "AGA": "R", "GGA": "G", "UGG": "W", "CGG": "R", "AGG": "R", "GGG": "G",
}

def translate_rna(rna):
    protein = ""
    for i in range(0, len(rna), 3):
        aa = codon_table[rna[i: i+3]]
        if aa == "Stop":
            break
        protein += aa

    return protein


def translate_dna(dna):
    return translate_rna(transcribe_dna(dna))


def get_reverse_complement(dna):
    complements = {
        "A": "T",
        "C": "G",
        "G": "C",
        "T": "A",
    }
    return "".join(complements[c] for c in dna[::-1])

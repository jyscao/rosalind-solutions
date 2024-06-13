def get_fasta_segs(data):
    segments, seg_id, curr_seg = {}, None, ""
    for line in data.strip().split("\n") + [">"]:
        if line.startswith(">"):
            if seg_id: segments[seg_id] = curr_seg
            seg_id, curr_seg = line[1:], ""
        else:
            curr_seg += line
    return segments


def get_prot_from_rna(s):
    codon_table = {
        "UUU": "F", "CUU": "L", "AUU": "I", "GUU": "V", "UUC": "F", "CUC": "L", "AUC": "I", "GUC": "V", "UUA": "L", "CUA": "L", "AUA": "I", "GUA": "V", "UUG": "L", "CUG": "L", "AUG": "M", "GUG": "V",
        "UCU": "S", "CCU": "P", "ACU": "T", "GCU": "A", "UCC": "S", "CCC": "P", "ACC": "T", "GCC": "A", "UCA": "S", "CCA": "P", "ACA": "T", "GCA": "A", "UCG": "S", "CCG": "P", "ACG": "T", "GCG": "A",
        "UAU": "Y", "CAU": "H", "AAU": "N", "GAU": "D", "UAC": "Y", "CAC": "H", "AAC": "N", "GAC": "D", "UAA": "Stop", "CAA": "Q", "AAA": "K", "GAA": "E", "UAG": "Stop", "CAG": "Q", "AAG": "K", "GAG": "E",
        "UGU": "C", "CGU": "R", "AGU": "S", "GGU": "G", "UGC": "C", "CGC": "R", "AGC": "S", "GGC": "G", "UGA": "Stop", "CGA": "R", "AGA": "R", "GGA": "G", "UGG": "W", "CGG": "R", "AGG": "R", "GGG": "G", 
    }

    prot = ""
    for i in range(0, len(s), 3):
        aa = codon_table[s[i: i+3]]
        if aa == "Stop": break
        prot += aa

    return prot


def remove_introns(segments):
    dna, *introns = segments.values()

    for it in introns:
        start = dna.index(it)
        dna = dna[:start] + dna[start + len(it):]

    return dna


if __name__ == "__main__":
    data = """
>Rosalind_10
ATGGTCTACATAGCTGACAAACAGCACGTAGCAATCGGTCGAATCTCGAGAGGCATATGGTCACATGATCGGTCGAGCGTGTTTCAAAGTTTGCGCCTAG
>Rosalind_12
ATCGGTCGAA
>Rosalind_15
ATCGGTCGAGCGTGT
    """

    spliced_dna = remove_introns(get_fasta_segs(data))
    protein = get_prot_from_rna("".join("U" if c == "T" else c for c in spliced_dna))
    assert protein == "MVYIADKQHVASREAYGHMFKVCA"

    print(protein)

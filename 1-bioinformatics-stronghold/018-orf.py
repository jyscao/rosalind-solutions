def get_fasta_segs(data):
    segments, seg_id, curr_seg = {}, None, ""
    for line in data.strip().split("\n") + [">"]:
        if line.startswith(">"):
            if seg_id: segments[seg_id] = curr_seg
            seg_id, curr_seg = line[1:], ""
        else:
            curr_seg += line
    return segments


def _get_start_stop_locs(rna):
    starts, stops = [], []
    for i in range(len(rna)):
        if rna[i: i+3] == "AUG":
            starts.append(i)
        if rna[i: i+3] in {"UAA", "UAG", "UGA"}:
            stops.append(i)
    return starts, stops


def _get_prot_from_rna(s):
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


def get_proteins(rna):
    from itertools import product

    starts, stops = _get_start_stop_locs(rna)

    proteins = set()
    for a, b in product(starts, stops):
        if (b - a) % 3 != 0 or a > b: continue
        proteins.add(_get_prot_from_rna(rna[a:b]))

    return proteins


def get_reverse_complement_rna(dna):
    complements = {
        "A": "U",
        "C": "G",
        "G": "C",
        "T": "A",
    }
    return "".join(complements[c] for c in dna[::-1])


if __name__ == "__main__":
    # change the input data below to the given value
    data = """
>Rosalind_3561
CTATACCCGTCCGTACTGCAGTGAATGTGATCATCGTGGATTGGCTCAGGTGACGAGCTG
GCATGGCGCTTGTAATTCTTATGGGAGCCAGTCTAAAAATAGCGAAGCCATCTTAAACCG
GCCGAGTGGACGGAGGAAGACAGTGGCCTTATAATTAGGCGCGCGCCGTTTAGGAAGGTT
GGGTAATGTGGACTGAGGCCCAAGGAAGACTACCATATCATCGTTGCCGAAATACAACTT
TATAGTGGAGATCTGTAGTGAGTAACAAACGTCATCTGATCCCAGGACAGGCTTGAGTCT
TTTGATCAGACCTGTAGAAGTCGCGCTATCCCGTCTCAGCGTCACGGGTGTGCGGTGCCG
ACAGAAGATGGTACACGGACGGGCACCGAACATCCACTACACGTGCCCCGTTCAAACGCA
AGTGTGAGTAGTCTTAATGGACATAAATAACTCACGATTAATGAAATAGCTATTTCATTA
ATCGTGAGTTATTTATGTCCATACCAATAGTGGCCGCCGCACCTGCCTGTCTCTCGTATG
CAAGCAGCAAGAGACGCTAACTTCTATATCCCCCCAGACACCGACCACTAGTCCTGGCTG
TAGTTCAATCGTCCAAGGTTTCGGCGTAGCATGACGCGCGCGTTTTCTTCAGCGACTGAC
CGGCCTTGGTGAGTGTTTTGAGGTACCTCTTAGTGTGCCATGTGGAGTCGTCTCAAATGC
AAGAGACGTCATTTAAGAAGTCACTGGGATAGTCTTCAACGGTGCCGCGGTAATCTGGTA
GAATTTCTCCCTGAATACAGAATAACGAGCTGAATAAAGGTCACTCTCCACTGGTAGCCT
GAAAGAATCGCGCGGTCGCGTTCCAATTCAATGAGTGACGAAACGACTCAGCTCACCCGA
ACAGCTAGATAAATCGTCGGATTCCGTCTCGCGTTTCG
    """
    _, dna = get_fasta_segs(data).popitem()
    rna = "".join("U" if c == "T" else c for c in dna)
    for prot in get_proteins(rna).union(get_proteins(get_reverse_complement_rna(dna))):
        print(prot)

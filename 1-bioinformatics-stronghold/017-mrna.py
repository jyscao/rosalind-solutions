def _get_aa_codon_map():
    from collections import defaultdict

    codon_table = {
        "UUU": "F", "CUU": "L", "AUU": "I", "GUU": "V", "UUC": "F", "CUC": "L", "AUC": "I", "GUC": "V", "UUA": "L", "CUA": "L", "AUA": "I", "GUA": "V", "UUG": "L", "CUG": "L", "AUG": "M", "GUG": "V",
        "UCU": "S", "CCU": "P", "ACU": "T", "GCU": "A", "UCC": "S", "CCC": "P", "ACC": "T", "GCC": "A", "UCA": "S", "CCA": "P", "ACA": "T", "GCA": "A", "UCG": "S", "CCG": "P", "ACG": "T", "GCG": "A",
        "UAU": "Y", "CAU": "H", "AAU": "N", "GAU": "D", "UAC": "Y", "CAC": "H", "AAC": "N", "GAC": "D", "UAA": "Stop", "CAA": "Q", "AAA": "K", "GAA": "E", "UAG": "Stop", "CAG": "Q", "AAG": "K", "GAG": "E",
        "UGU": "C", "CGU": "R", "AGU": "S", "GGU": "G", "UGC": "C", "CGC": "R", "AGC": "S", "GGC": "G", "UGA": "Stop", "CGA": "R", "AGA": "R", "GGA": "G", "UGG": "W", "CGG": "R", "AGG": "R", "GGG": "G", 
    }

    aa_codons = defaultdict(list)
    for codon, prot in codon_table.items():
        aa_codons[prot].append(codon)

    return {aa: len(cs) for aa, cs in aa_codons.items()}


def get_mrna_counts(s):
    aa_codon_counts = _get_aa_codon_map()
    res = aa_codon_counts["Stop"]
    for aa in s:
        res *= aa_codon_counts[aa]
        res %= 1_000_000
    return res


if __name__ == "__main__":
    s = "MA"

    mc = get_mrna_counts(s)
    assert mc == 12

    print(mc)

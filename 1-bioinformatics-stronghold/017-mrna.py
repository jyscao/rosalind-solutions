from utils import codon_table


def _get_aa_codon_map():
    from collections import defaultdict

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

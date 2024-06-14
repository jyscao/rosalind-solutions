from utils import parse_fasta


def calc_perfect_matchings(rna):
    from collections import Counter
    from math import factorial

    bpc = Counter(rna)
    assert bpc["A"] == bpc["U"] and bpc["C"] == bpc["G"]

    # NOTE: the formula given in the question description [i.e. p_n=(2n−1)⋅p_(n−1)]
    #       does not apply here, b/c RNA bonding does not create a complete graph
    return factorial(bpc["A"]) * factorial(bpc["C"])


if __name__ == "__main__":
    data = """
>Rosalind_23
AGCUAGUCAU
    """

    rna = parse_fasta(data, single_str=True)
    n_pm = calc_perfect_matchings(rna)
    assert n_pm == 12

    print(n_pm)

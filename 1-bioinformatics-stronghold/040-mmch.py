from utils import parse_fasta


def calc_maximum_matchings(rna):
    from collections import Counter
    from math import factorial

    # NOTE: the following check accounts for the edge-case raised by this comment - https://rosalind.info/problems/mmch/solutions/#comment-5385
    if "".join(sorted(set(rna))) in {"AC", "AG", "CU", "GU"}:
        return 0

    bpc = Counter(rna)
    a, b = (bpc["A"], bpc["U"]) if bpc["A"] >= bpc["U"] else (bpc["U"], bpc["A"])
    c, d = (bpc["G"], bpc["C"]) if bpc["G"] >= bpc["C"] else (bpc["C"], bpc["G"])

    # NOTE: when considering matchings for AU, the larger base count determines the number of choices
    #       available to the other base to bond to; i.e. if there are m A's and n U's, with m >= n then
    #       there are C(m,1) * C(m-1,1) * C(m-2,1) * ... C(m-n+1,1) number of ways to create matchings;
    #       which is equivalent to factorial(m)/factorial(m - n). Also note that when m == n, this expr
    #       degenerates into factorial(m), which is the result we obtained in question 026-pmch
    return factorial(a) // factorial(a - b) * factorial(c) // factorial(c - d)


if __name__ == "__main__":
    data = """
>Rosalind_92
AUGCUUC
    """

    rna = parse_fasta(data, single_str=True)
    n_pm = calc_maximum_matchings(rna)
    assert n_pm == 6

    print(n_pm)

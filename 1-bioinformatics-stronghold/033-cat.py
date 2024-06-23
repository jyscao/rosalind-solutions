from collections import Counter
from functools import cache
from math import comb


def calc_catalan_n(n):
    return int(1 / (n + 1) * comb(2 * n, n))


def get_complement_base(base):
    return {"A": "U", "C": "G", "G": "C", "U": "A"}[base]


@cache
def get_noncrossing_pmch_count(rna):
    # empty RNA string corresponds to the 0-th Catalan number, which equals 1
    if rna == "":
        return 1

    rc = Counter(rna)
    has_balanced_bases = rc["A"] == rc["U"] and rc["C"] == rc["G"]

    # a perfect matching is impossible if the complementary bases have diff counts
    if not has_balanced_bases:
        return 0
    # the RNA sequence is only composed of 2 complementary bases (A&U or C&G), and
    # is alternating, i.e. of the form "AUAUAU", "GCGC", etc., then it will have C_n
    # non-crossing perfect matchings, where n is the num of complementary base-pairs
    elif (has_balanced_bases and set(rna) == 2 and
          rna[0] == get_complement_base(rna[1]) and
          all(x == rna[0] for x in rna[0::2]) and all(y == rna[1] for y in rna[1::2])):
        return calc_catalan_n(rc[rna[0]])
    
    b0, matchings = rna[0], 0
    # try all valid pairing positions, i.e. indices which leave both
    # substrings split by the valid bond b/w b0 & bi w/ even lengths
    for i in range(1, len(rna), 2):
        if rna[i] == get_complement_base(b0):
            matchings += (get_noncrossing_pmch_count(rna[1:i]) *
                          get_noncrossing_pmch_count(rna[i+1:]))

    return matchings % 1_000_000


if __name__ == "__main__":
    rna = "AUAU"

    noncrossing_pmch_count = get_noncrossing_pmch_count(rna)
    assert noncrossing_pmch_count == 2

    print(noncrossing_pmch_count)

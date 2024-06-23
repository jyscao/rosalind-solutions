from functools import cache


def get_complement_base(base):
    return {"A": "U", "C": "G", "G": "C", "U": "A"}[base]


@cache
def get_noncrossing_match_count(rna):
    if rna == "":
        return 1

    # the 1st base of the RNA strand need not be involved in a secondary structure bond
    matchings = get_noncrossing_match_count(rna[1:])
    # try to match against all other base pairs in the RNA strand
    for i in range(1, len(rna)):
        if rna[0] == get_complement_base(rna[i]):
            matchings += (get_noncrossing_match_count(rna[1:i]) *
                          get_noncrossing_match_count(rna[i+1:]))

    return matchings % 1_000_000


if __name__ == "__main__":
    rna = "AUAU"

    noncrossing_matching_count = get_noncrossing_match_count(rna)
    assert noncrossing_matching_count == 7

    print(noncrossing_matching_count)

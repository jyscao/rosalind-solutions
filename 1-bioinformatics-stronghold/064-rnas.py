from functools import cache


def get_complement_base(base):
    # G-U bonds are known as "wobble" base-pairings
    return {"A": "U", "C": "G", "G": "CU", "U": "AG"}[base]


@cache
def get_noncrossing_sec_struct_counts(rna, k):
    if rna == "":
        return 1

    # the 1st base of the RNA strand need not be involved in a secondary structure bond
    matchings = get_noncrossing_sec_struct_counts(rna[1:], k)
    # try to match against all base pairs in the RNA that are at least k-positions away
    for i in range(k, len(rna)):
        if rna[0] in get_complement_base(rna[i]):
            matchings += (get_noncrossing_sec_struct_counts(rna[1:i], k) *
                          get_noncrossing_sec_struct_counts(rna[i+1:], k))

    return matchings


if __name__ == "__main__":
    rna = "AUGCUAGUACGGAGCGAGUCUAGCGAGCGAUGUCGUGAGUACUAUAUAUGCGCAUAAGCCACGU"
    k = 4

    noncrossing_sec_struct_counts = get_noncrossing_sec_struct_counts(rna, k)
    assert noncrossing_sec_struct_counts == 284850219977421

    print(noncrossing_sec_struct_counts)

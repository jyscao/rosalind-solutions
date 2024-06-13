def get_nucleotide_counts(s):
    from collections import Counter
    nc = Counter(s)
    return nc['A'], nc['C'], nc['G'], nc['T']


if __name__ == "__main__":
    s = "AGCTTTTCATTCTGACTGCAACGGGCAATATGTCTCTGTGTGGATTAAAAAAAGAGTGTCTGATAGCAGC"

    counts = get_nucleotide_counts(s)
    assert counts == (20, 12, 17, 21)

    print(" ".join(str(cnt) for cnt in counts))

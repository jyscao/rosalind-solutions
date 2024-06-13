from functools import cache

@cache
def get_kmers(n):
    if n == 1:
        return alphabet

    kmers = []
    for char in alphabet:
        for sub_kmer in get_kmers(n - 1):
            kmers.append(f"{char}{sub_kmer}")
    return kmers


if __name__ == "__main__":
    alphabet, n = "A C G T".split(" "), 2

    kmers = get_kmers(n)
    assert kmers == ["AA","AC","AG","AT","CA","CC","CG","CT","GA","GC","GG","GT","TA","TC","TG","TT"]

    for km in kmers:
        print(km)

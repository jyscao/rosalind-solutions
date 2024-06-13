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
    # change the inputs below to the given value
    alphabet, n = "A B C D E F G".split(" "), 3
    kmers = get_kmers(n)
    for km in kmers:
        print(km)

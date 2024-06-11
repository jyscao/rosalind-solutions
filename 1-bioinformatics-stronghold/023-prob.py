def get_prob(nc, gcp):
    from math import log10

    p_at, p_gc = (1-gcp)/2, gcp/2
    n_ps = {"A": p_at, "C": p_gc, "G": p_gc, "T": p_at}

    return sum((log10(p ** nc[n]) for (n, p) in n_ps.items()))


if __name__ == "__main__":
    from collections import Counter

    # change the inputs below to the given values
    s = "CGATAGGCACCGAAGCAAAACACCTCTTAATCCGTGCACATATGTTAAGCATCATGCTTGAAGACCTCCAAAATCTTCCAAGTTCCCGTGGGATTCTGG"
    nc = Counter(s)

    gc_ps = [0.081, 0.148, 0.164, 0.215, 0.314, 0.337, 0.411, 0.425, 0.497, 0.550, 0.613, 0.670, 0.724, 0.788, 0.833, 0.888, 0.945]
    for gcp in gc_ps:
        print(round(get_prob(nc, gcp), 4), end=" ")
    print()

def get_log_prob(nc, gcp):
    from math import log10

    p_at, p_gc = (1-gcp)/2, gcp/2
    n_ps = {"A": p_at, "C": p_gc, "G": p_gc, "T": p_at}

    return sum((log10(p ** nc[n]) for (n, p) in n_ps.items()))


if __name__ == "__main__":
    from collections import Counter

    s, gc_ps = "ACGATACAA", [0.129,0.287,0.423,0.476,0.641,0.742,0.783]
    example_output = [-5.737,-5.217,-5.263,-5.360,-5.958,-6.628,-7.009]

    nc = Counter(s)
    for i, gcp in enumerate(gc_ps):
        log_prob = get_log_prob(nc, gcp)
        assert abs(log_prob - example_output[i]) < 0.001
        print(round(log_prob, 4), end=" ")
    print()

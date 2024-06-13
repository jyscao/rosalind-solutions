def get_prob_promoter(gcp, s):
    p_at, p_gc = (1-gcp)/2, gcp/2
    n_ps = {"A": p_at, "C": p_gc, "G": p_gc, "T": p_at}

    prob = 1
    for c in s:
        prob *= n_ps[c]

    return prob


if __name__ == "__main__":
    N, gcp, s = 90000, 0.6, "ATAGCCGA"

    p_not_promoter_single = 1 - get_prob_promoter(gcp, s)
    p_at_least_1_random_is_promoter = 1 - p_not_promoter_single ** N
    assert abs(p_at_least_1_random_is_promoter - 0.689) < 0.001

    print(p_at_least_1_random_is_promoter)

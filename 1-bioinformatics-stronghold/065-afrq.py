def get_prob_at_least_1_recessive_allele(p_homo_rec):
    from math import sqrt

    p_rec = sqrt(p_homo_rec)
    # p_hetero = 2 * (1 - p_rec) * p_rec
    # return p_hetero + p_homo_rec

    # see this comment for the simplification - https://rosalind.info/problems/afrq/solutions/#comment-2408
    return 2 * p_rec - p_homo_rec


if __name__ == "__main__":
    P = [0.1,0.25,0.5]

    p_res = [get_prob_at_least_1_recessive_allele(p) for p in P]
    assert all(abs(p - x) < 0.001 for (p, x) in zip(p_res, [0.532,0.75,0.914]))

    print(" ".join(str(p) for p in p_res))

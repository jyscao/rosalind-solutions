def get_prob_array(n):
    from math import comb

    p_arr, n_chrm, p_curr = [], 2*n, 0
    q = 1 / 2 ** n_chrm
    for k in range(n_chrm, 0, -1):
        p_curr += comb(n_chrm, k) * q
        p_arr.append(p_curr)
    return p_arr[::-1]



if __name__ == "__main__":
    from math import log10

    n = 5

    p_arr_log10 = [log10(p) for p in get_prob_array(n)]
    assert all(abs(lp - lx) < 0.001 for (lp, lx) in zip(p_arr_log10, [0.000,-0.004,-0.024,-0.082,-0.206,-0.424,-0.765,-1.262,-1.969,-3.010]))

    print(" ".join(str(lp) for lp in p_arr_log10))

def calc_comb_sum(n, m):
    from math import comb

    res, MOD = 0, 1_000_000
    for k in range(m, n + 1):
        res += comb(n, k) % MOD
    return res % MOD


if __name__ == "__main__":
    n, m = 6, 3

    comb_sum = calc_comb_sum(n, m)
    assert comb_sum == 42

    print(comb_sum)

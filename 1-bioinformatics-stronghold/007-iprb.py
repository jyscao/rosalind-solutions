def get_dom_pheno_prob(k, m, n):

    def get_mate_combo_pairing_prob(p, q):
        match (p, q):
            case ("XX", "XX"):
                x, y = k, (k - 1)
            case ("XX", "Xx"):
                x, y = k, m
            case ("XX", "xx"):
                x, y = k, n
            case ("Xx", "XX"):
                x, y = m, k
            case ("Xx", "Xx"):
                x, y = m, (m - 1)
            case ("Xx", "xx"):
                x, y = m, n
            case ("xx", "XX"):
                x, y = n, k
            case ("xx", "Xx"):
                x, y = n, m
            case ("xx", "xx"):
                x, y = n, (n - 1)
            case _:
                raise Exception("this should never be reached")
        T = k + m + n
        return x * y / (T * (T - 1))

    mating_combo_to_dom_prob = {
        ("XX", "XX"): 1,
        ("XX", "Xx"): 1,
        ("XX", "xx"): 1,
        ("Xx", "XX"): 1,
        ("Xx", "Xx"): 3/4,
        ("Xx", "xx"): 1/2,
        ("xx", "XX"): 1,
        ("xx", "Xx"): 1/2,
        ("xx", "xx"): 0,
    }

    return sum(get_mate_combo_pairing_prob(*mc) * dp for (mc, dp) in mating_combo_to_dom_prob.items())


if __name__ == "__main__":
    k, m, n = 2, 2, 2
    
    p_dom = get_dom_pheno_prob(k, m, n)
    assert abs(p_dom - 0.78333) < 0.001

    print(p_dom)

def get_n_dominant(mating_pairs):
    mating_pairs_to_dom_prob = {
        ("XX", "XX"): 1,
        ("XX", "Xx"): 1,
        ("XX", "xx"): 1,
        ("Xx", "Xx"): 3/4,
        ("Xx", "xx"): 1/2,
        ("xx", "xx"): 0,
    }
    return sum(2 * mating_pairs[i] * dom_prob for i, (_, dom_prob) in enumerate(mating_pairs_to_dom_prob.items()))


if __name__ == "__main__":
    mating_pairs = [1, 0, 0, 1, 0, 1]

    n_dominant = get_n_dominant(mating_pairs)
    assert n_dominant == 3.5

    print(n_dominant)

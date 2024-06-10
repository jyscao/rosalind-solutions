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
    # change the inputs below to the given values
    mating_pairs = [17352, 17633, 17170, 19679, 19751, 18250]
    print(get_n_dominant(mating_pairs))

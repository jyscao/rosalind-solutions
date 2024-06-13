def get_hamm_dist(s, t):
    return sum(c != d for c, d in zip(s, t))


if __name__ == "__main__":
    s = "GAGCCTACTAACGGGAT"
    t = "CATCGTAATGACGGCCT"

    hd = get_hamm_dist(s, t)
    assert hd == 7

    print(hd)

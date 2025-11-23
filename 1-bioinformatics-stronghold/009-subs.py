def get_ss_locs(s, t):
    # TODO: solve using better string matching algorithm (e.g. KMP, Rabin-Karp, Z-function)
    ss_locs = []
    for i in range(len(s)):
        if s[i:].startswith(t):
            ss_locs.append(i + 1)
    return ss_locs


if __name__ == "__main__":
    s = "GATATATGCATATACTT"
    t = "ATAT"

    ss_locs = get_ss_locs(s, t)
    assert ss_locs == [2, 4, 10]

    print(" ".join(str(p) for p in ss_locs))

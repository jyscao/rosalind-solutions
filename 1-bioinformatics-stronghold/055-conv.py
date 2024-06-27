from collections import Counter


def calc_spectral_convolution(s1, s2):
    spec_conv_raw = Counter()
    for v1, c1 in Counter(s1).items():
        for v2, c2 in Counter(s2).items():
            spec_conv_raw[v1 - v2] += c1 * c2

    diff_grps, prev_diff, curr_grp = [], None, []
    for diff, cnt in sorted(spec_conv_raw.items()) + [(float("inf"), 0)]:
        if prev_diff and (diff - prev_diff) <= 1e-5:
            curr_grp.append((diff, cnt))
        else:
            if prev_diff is not None:
                diff_grps.append(curr_grp)
            prev_diff, curr_grp = diff, [(diff, cnt)]

    spec_conv = Counter()
    for dg in diff_grps:
        diff_sum, diff_cnts = [sum(x) for x in zip(*dg)]
        spec_conv[diff_sum/len(dg)] = diff_cnts

    return spec_conv


if __name__ == "__main__":
    data = """
186.07931 287.12699 548.20532 580.18077 681.22845 706.27446 782.27613 968.35544 968.35544
101.04768 158.06914 202.09536 318.09979 419.14747 463.17369
    """

    s1, s2 = [[float(vstr) for vstr in sdat.split(" ")] for sdat in data.strip().split("\n")]

    spec_conv = calc_spectral_convolution(s1, s2)
    x, mult = spec_conv.most_common(1)[0]
    assert abs(x - 85.03163) < 1e-5 and mult == 3

    print(mult)
    print(abs(round(x, 5)))

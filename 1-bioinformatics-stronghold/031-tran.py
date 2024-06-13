from utils import parse_fasta


def calc_ts_tv_ratio(s, t):
    transitions = {"AG", "GA", "CT", "TC"}
    n_ts, n_tv = 0, 0
    for x, y in zip(s, t):
        if x == y:
            continue
        elif f"{x}{y}" in transitions:
            n_ts += 1
        else:
            n_tv += 1
    return n_ts / n_tv


if __name__ == "__main__":
    data = """
>Rosalind_0209
GCAACGCACAACGAAAACCCTTAGGGACTGGATTATTTCGTGATCGTTGTAGTTATTGGA
AGTACGGGCATCAACCCAGTT
>Rosalind_2200
TTATCTGACAAAGAAAGCCGTCAACGGCTGGATAATTTCGCGATCGTGCTGGTTACTGGC
GGTACGAGTGTTCCTTTGGGT
    """

    s, t = parse_fasta(data)
    ts_tv_ratio = calc_ts_tv_ratio(s, t)
    assert abs(ts_tv_ratio - 1.21428571429) < 0.001

    print(ts_tv_ratio)

def get_fasta_segs(data):
    segments, seg_id, curr_seg = {}, None, ""
    for line in data.strip().split("\n") + [">"]:
        if line.startswith(">"):
            if seg_id:
                segments[seg_id] = curr_seg
            seg_id, curr_seg = line[1:], ""
        else:
            curr_seg += line
    return segments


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

    s, t = get_fasta_segs(data).values()
    ts_tv_ratio = calc_ts_tv_ratio(s, t)
    assert abs(ts_tv_ratio - 1.21428571429) < 0.001

    print(ts_tv_ratio)

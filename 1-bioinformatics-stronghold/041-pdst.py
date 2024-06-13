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


def calc_dist_mat(segs):
    m, n = len(segs), len(segs[0])
    D = [[0.0] * m for _ in range(m)]
    for i in range(m):
        for j in range(i):
            D[i][j] = D[j][i] = sum(s != t for (s, t) in zip(segs[i], segs[j])) / n
    return D


if __name__ == "__main__":
    data = """
>Rosalind_9499
TTTCCATTTA
>Rosalind_0942
GATTCATTTC
>Rosalind_6568
TTTCCATTTT
>Rosalind_1833
GTTCCATTTA
    """

    segments = list(get_fasta_segs(data).values())
    D = calc_dist_mat(segments)
    assert D == [[0.00000,0.40000,0.10000,0.10000],[0.40000,0.00000,0.40000,0.30000],[0.10000,0.40000,0.00000,0.20000],[0.10000,0.30000,0.20000,0.00000]]

    for row in D:
        print(" ".join(f"{d:.5f}" for d in row))

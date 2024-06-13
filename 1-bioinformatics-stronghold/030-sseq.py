from utils import parse_fasta


def get_subseq_pos(s, t):
    pos, j = [], 0
    for i, c in enumerate(s):
        if c == t[j]:
            pos.append(i + 1)   # +1 to make the positions 1-indexed
            j += 1
        if j == len(t):
            break
    return pos


if __name__ == "__main__":
    data = """
>Rosalind_14
ACGTACGTGACG
>Rosalind_18
GTA
    """

    s, t = parse_fasta(data)
    ssq_pos = get_subseq_pos(s, t)
    assert ssq_pos == [3,4,5]

    print(" ".join(str(i) for i in ssq_pos))

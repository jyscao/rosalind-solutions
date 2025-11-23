from utils import parse_fasta


def get_longest_common_motif(segs_len_sorted):
    # TODO: solve using DP and/or better string matching algorithm (e.g. KMP, Rabin-Karp, Z-function)
    s0, N = segs_len_sorted[0], len(segs_len_sorted)
    for slen in range(len(s0), 0, -1):
        for i in range(0, len(s0) - slen + 1):
            n_matched, ss = 1, s0[i: i + slen]
            for seg in segs_len_sorted[1:]:
                if ss in seg:
                    n_matched += 1
                else:
                    break
            if n_matched == N:
                return ss
    return ""


if __name__ == "__main__":
    data = """
>Rosalind_1
GATTACA
>Rosalind_2
TAGACCA
>Rosalind_3
ATACA
    """

    segs_len_sorted = sorted(parse_fasta(data), key=len)
    longest_common_motif = get_longest_common_motif(segs_len_sorted)
    assert longest_common_motif in {"TA", "AC", "CA"}

    print(longest_common_motif)

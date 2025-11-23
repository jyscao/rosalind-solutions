from utils import parse_fasta


def _get_overlap_length(s, t):
    M, N = len(s), len(t)
    m, n = sum(divmod(M, 2)), sum(divmod(N, 2))

    t_pfx = t[:n+1]
    for i in range(n+1, N):
        t_pfx += t[i]
        if s.endswith(t_pfx):
            assert len(t_pfx) >= m
            return len(t_pfx)
    return 0


def get_matched_segs(labeled_segs):
    from itertools import combinations

    matched_segs, pfx_mch, sfx_mch = [], set(), set()
    for (a, s), (b, t) in combinations(labeled_segs.items(), 2):    # consider all possible combos b/w 2 different segments
        apm, asm = a in pfx_mch, a in sfx_mch   # existing affix-matching status for a
        bpm, bsm = b in pfx_mch, b in sfx_mch   # existing affix-matching status for a

        st_overlap = 0
        if not asm and not bpm:
            st_overlap = _get_overlap_length(s, t)

        ts_overlap = 0
        if not apm and not bsm:
            ts_overlap = _get_overlap_length(t, s)

        assert not (st_overlap and ts_overlap)  # 2 segments cannot match on both ends
        if st_overlap:
            pfx_mch.add(b)
            sfx_mch.add(a)
            matched_segs.append((a, b, st_overlap))
        elif ts_overlap:
            pfx_mch.add(a)
            sfx_mch.add(b)
            matched_segs.append((b, a, ts_overlap))

    assert len(matched_segs) == len(labeled_segs) - 1   # there should be N-1 edges, where N is the number of segments
    return matched_segs


def combine_segments(labeled_segs, matched_segs):
    from collections import Counter

    edge_map, edge_counts = {}, Counter()
    for (src, dst, ovl) in matched_segs:
        edge_map[src] = (dst, ovl)
        edge_counts[src] += 1
        edge_counts[dst] += 1

    ends = [sid for (sid, ecnt) in edge_counts.items() if ecnt == 1]
    assert len(ends) == 2   # only the start & end nodes should have degree of 1 (all other nodes have degree of 2)

    node, seg_cnt = (ends[0] if ends[0] in edge_map else ends[1]), 1
    superstring = labeled_segs[node]
    while node in edge_map:
        node, ovl = edge_map[node]
        superstring += labeled_segs[node][ovl:]
        seg_cnt += 1

    assert seg_cnt == len(labeled_segs)     # verify that all segments were used
    return superstring


if __name__ == "__main__":
    data = """
>Rosalind_56
ATTAGACCTG
>Rosalind_57
CCTGCCGGAA
>Rosalind_58
AGACCTGCCG
>Rosalind_59
GCCGGAATAC
    """

    labeled_segs = parse_fasta(data, load_as_dict=True)
    matched_segs = get_matched_segs(labeled_segs)
    superstring = combine_segments(labeled_segs, matched_segs)

    assert superstring == "ATTAGACCTGCCGGAATAC"
    print(superstring)


# TODO: study this solution which uses the reverse-complement - https://rosalind.info/problems/long/solutions/#comment-324
# TODO: possibly solve using better string matching algorithm (e.g. KMP, Rabin-Karp, Z-function)



# TODO: solve similar LC problem - https://leetcode.com/problems/find-the-shortest-superstring/description/

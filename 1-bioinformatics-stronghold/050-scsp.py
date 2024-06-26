from importlib import import_module


def get_lcs_and_indices_in_st(s, t):
    m, n = len(s), len(t)
    lcs_tbl = import_module("038-lcsq").get_longest_common_subseq_table(s, t)

    lcs_idx_s, lcs_idx_t = {}, {}
    def _backtrack(i, j):
        if i == -1 or j == -1:
            return ""

        if s[i] == t[j]:
            lcs_idx, lcs_char = lcs_tbl[i][j] - 1, s[i]
            lcs_idx_s[(i, lcs_char)] = lcs_idx_t[(j, lcs_char)] = (lcs_idx, lcs_char)
            return _backtrack(i-1, j-1) + lcs_char
        elif lcs_tbl[i-1][j] > lcs_tbl[i][j-1]:
            return _backtrack(i-1, j)
        elif lcs_tbl[i-1][j] <= lcs_tbl[i][j-1]:
            return _backtrack(i, j-1)
        else:
            raise Exception("this should never be reached")
    lcsq = _backtrack(m-1, n-1)

    return lcsq, (lcs_idx_s, lcs_idx_t)


# NOTE: the idea used below to reconstruct the shortest common supersequence is taken
#       from Wikipedia - https://en.wikipedia.org/wiki/Shortest_common_supersequence
def get_shorest_common_superseq(s, t):
    lcsq, (lcs_idx_s, lcs_idx_t) = get_lcs_and_indices_in_st(s, t)

    scs, m, n = "", len(s), len(t)
    a, b, c = 0, 0, 0       # init ptrs to track the traversal positions of s, t & lcsq
    while c < len(lcsq):    # loop as long as the lcsq of s & t has yet to be exhausted
        x, y = s[a], t[b]   # get chars at pointer-positions of s & t respectively

        # current chars of both s & t are at one of the lcsq chars
        if ((a, x) in lcs_idx_s and (b, y) in lcs_idx_t
            and lcs_idx_s[(a, x)] == lcs_idx_t[(b, y)]):
            scs += x
            a += 1
            b += 1
            c += 1
        # current char of s is at one of the lcsq chars, so advance t only
        elif (a, x) in lcs_idx_s:
            scs += y
            b += 1
        # current char of t is at one of the lcsq chars, so advance s only
        elif (b, y) in lcs_idx_t:
            scs += x
            a += 1
        # neither s nor t are at any of lcsq's chars, so append then advance both
        else:
            scs += f"{x}{y}"
            a += 1
            b += 1

    if a < m:
        scs += s[a:]
    if b < n:
        scs += t[b:]

    return scs


if __name__ == "__main__":
    s = "ATCTGAT"
    t = "TGCATA"

    shortest_common_superseq = get_shorest_common_superseq(s, t)
    assert shortest_common_superseq in {"ATGCATGAT", "ATCTGCATA"}

    print(shortest_common_superseq)

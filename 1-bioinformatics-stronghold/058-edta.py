from utils import parse_fasta
import math


# NOTE: the implementation below is taken directly from: https://en.wikipedia.org/wiki/Levenshtein_distance#Iterative_with_full_matrix
def gen_edit_dist_mat(s, t):
    m, n = len(s) + 1, len(t) + 1
    dist_mat = [[0] * n for _ in range(m)]

    for i in range(1, m):
        dist_mat[i][0] = i

    for j in range(1, n):
        dist_mat[0][j] = j

    for i in range(1, m):
        for j in range(1, n):
            dist_mat[i][j] = min(dist_mat[i-1][j] + 1,
                                 dist_mat[i][j-1] + 1,
                                 dist_mat[i-1][j-1] + int(s[i-1] != t[j-1]))

    return dist_mat


# NOTE: the constructed alignments are not unique
def align_edits(s, t, dist_mat):
    dist0, m, n = dist_mat[-1][-1], len(dist_mat), len(dist_mat[0])

    (s_, t_), (i, j) = ("", ""), (m-1, n-1)
    while i > 0 or j > 0:
        substitution = dist_mat[i-1][j-1] if i > 0 and j > 0 else math.inf
        deletion     = dist_mat[i-1][j] if i > 0 else math.inf
        insertion    = dist_mat[i][j-1] if j > 0 else math.inf
        dist1        = min(deletion, insertion, substitution)

        # NOTE: deletions & insertions are given precedence over
        # substitutions to maximize matching basepairs; producing
        # (PRETTY--, PR-TTEIN) instead of (PRET_TY, PRTTEIN)
        if deletion < dist0 and deletion == dist1:      # deletion works and is best
            s_ += s[i-1]
            t_ += "-"
            i -= 1
        elif insertion < dist0 and insertion == dist1:  # insertion works and is best
            s_ += "-"
            t_ += t[j-1]
            j -= 1
        else:                                           # substitution is best
            s_ += s[i-1]
            t_ += t[j-1]
            i -= 1
            j -= 1

        dist0 = dist1

    return s_[::-1], t_[::-1]


if __name__ == "__main__":
    data = """
>Rosalind_43
PRETTY
>Rosalind_97
PRTTEIN
    """

    s, t = parse_fasta(data)

    dist_mat = gen_edit_dist_mat(s, t)
    min_dist = dist_mat[-1][-1]
    assert min_dist == 4

    s_, t_ = align_edits(s, t, dist_mat)
    assert s_ == "PRETTY--" and t_ == "PR-TTEIN"

    print(min_dist)
    print(s_)
    print(t_)

from functools import cache
from utils import parse_fasta


@cache
def calc_edit_distance(s, t):
    if s == "":
        return len(t)
    elif t == "":
        return len(s)

    s_, t_ = s[1:], t[1:]
    if s[0] == t[0]:
        return calc_edit_distance(s_, t_)
    else:
        delete = calc_edit_distance(s_, t)
        insert = calc_edit_distance(s, t_)
        substitue = calc_edit_distance(s_, t_)
        return 1 + min(delete, insert, substitue)


# TODO: also solve using bottom-up DP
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



if __name__ == "__main__":
    # NOTE: the below increase to the default recursion-limit is required for the actual input
    # import sys
    # sys.setrecursionlimit(3500)

    data = """
>Rosalind_39
PLEASANTLY
>Rosalind_11
MEANLY
    """

    s, t= parse_fasta(data)

    edit_dist = calc_edit_distance(s, t)
    assert edit_dist == 5

    print(edit_dist)

    dist_mat = gen_edit_dist_mat(s, t)
    # print(dist_mat[-1][-1])
    for row in dist_mat:
        print(row)

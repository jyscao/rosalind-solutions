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

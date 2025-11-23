from utils import parse_fasta


# NOTE: review this Wikipedia page for algorithmic details - https://en.wikipedia.org/wiki/Longest_common_subsequence#Code_for_the_dynamic_programming_solution
def get_longest_common_subseq_table(s, t):
    m, n = len(s), len(t)

    dp = [[0 for _ in range(n)] for _ in range(m)]
    for i in range(m):
        x = s[i]
        for j in range(n):
            y = t[j]
            if i == 0 and j == 0:
                dp[0][0] = int(x == y)
            elif i == 0:
                dp[0][j] = 1 if x == y else dp[0][j-1]
            elif j == 0:
                dp[i][0] = 1 if x == y else dp[i-1][0]
            else:
                dp[i][j] = dp[i-1][j-1] + 1 if x == y else max(dp[i-1][j], dp[i][j-1])

    return dp


def construct_longest_common_subseq(s, t):
    m, n = len(s), len(t)
    lcs_tbl = get_longest_common_subseq_table(s, t)

    # # TODO: check out the recursion-less LCS reading code from Rosetta Code - https://rosettacode.org/wiki/Longest_common_subsequence#Python
    # lcsq, j = "", n-1
    # for i in range(1, m):
    #     if dp[i][j] != dp[i-1][j]:
    #         lcsq += s[i-1]
    #     if i == m - 1:
    #         lcsq += s[i]
    #
    # print(lcsq)
    # return lcsq

    def backtrack(i, j):
        if i == -1 or j == -1:
            return ""

        if s[i] == t[j]:
            return backtrack(i-1, j-1) + s[i]
        elif lcs_tbl[i-1][j] > lcs_tbl[i][j-1]:
            return backtrack(i-1, j)
        elif lcs_tbl[i-1][j] <= lcs_tbl[i][j-1]:
            return backtrack(i, j-1)
        else:
            raise Exception("this should never be reached")

    return backtrack(m-1, n-1)


if __name__ == "__main__":
    # NOTE: the below increase to the default recursion-limit is required for the actual input
    # import sys
    # sys.setrecursionlimit(1500)

    data = """
>Rosalind_23
AACCTTGG
>Rosalind_64
ACACTGTGA
    """

    s, t = parse_fasta(data)

    lcsq = construct_longest_common_subseq(s, t)
    assert lcsq in {"AACTGG", "ACCTGG", "AACTTG", "ACCTTG"}

    print(lcsq)

# NOTE: review this Wikipedia page for algorithmic details - https://en.wikipedia.org/wiki/Longest_increasing_subsequence#Efficient_algorithms
def get_longest_inc_subseq(n, sequence):
    from bisect import bisect_left

    L, M, P = 0, [-1] * (n + 1), [-1] * n
    for i, x in enumerate(sequence):
        q = bisect_left(M, x, 1, L+1, key=lambda j: sequence[j])
        L, M[q], P[i] = max(L, q), i, M[q-1]

    lgis, k = [], M[L]
    for _ in range(L):
        lgis.append(sequence[k])
        k = P[k]

    return lgis[::-1]


if __name__ == "__main__":
    n = 5
    sequence = [5,1,4,2,3]

    lgis = get_longest_inc_subseq(n, sequence)
    assert lgis == [1,2,3]
    print(" ".join(str(x) for x in lgis))

    lgds = [-x for x in get_longest_inc_subseq(n, [-x for x in sequence])]
    assert lgds == [5,4,3] or lgds == [5,4,2]
    print(" ".join(str(x) for x in lgds))

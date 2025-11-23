# from collections import deque
import heapq


def get_hamm_dist(x, y):
    return sum(i != j for (i, j) in zip(x, y))


# TODO: create graph of permutations, where nodes are permutations, and edges are inversions, then try Dijkstra's
def get_reversal_dist(p, q, rev_bounds):
    # queue, seen = deque([(p, get_hamm_dist(p, q), 0)]), {p}
    pq, seen = [(0, get_hamm_dist(p, q), p)], set()

    # while queue:
    while pq:
        # x, hd, dist = queue.popleft()
        dist, _, x = heapq.heappop(pq)
        # print(x, dist)

        if x in seen:
            continue
        print(x, dist)

        if x == q:
            return dist

        for (j, i) in rev_bounds:
            y = x[:j] + x[j:i][::-1] + x[i:]
            # new_hd = get_hamm_dist(y, q)
            heapq.heappush(pq, (dist + 1, get_hamm_dist(y, q), y))

            # if new_hd <= hd and y not in seen:
            #     queue.append((y, new_hd, dist + 1))
            #     seen.add(y)
        seen.add(x)

    return float("inf")


if __name__ == "__main__":
    data = """
3 9 10 4 1 8 6 7 5 2
2 9 8 5 1 7 3 4 6 10
    """

    split_seq = lambda seq_str: tuple(int(x) for x in seq_str.split())
    perm_pairs = [[split_seq(p1), split_seq(p2)] for (p1, p2)
                  in (ppl.split("\n") for ppl in data.strip().split("\n\n"))]
    # print(perm_pairs)

    N = len(perm_pairs[0][0])
    REV_BOUNDS = [(j, i) for i in range(N + 1) for j in range(i - 1)]

    res = []
    for p, q in perm_pairs:
        res.append(get_reversal_dist(p, q, REV_BOUNDS))
    print(res)



# TODO: contribute this question to LeetCode

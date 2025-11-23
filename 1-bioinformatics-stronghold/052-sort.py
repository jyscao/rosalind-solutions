import heapq
from collections import deque

def get_hamm_dist(x, y):
    return sum(i != j for (i, j) in zip(x, y))


def get_reversal_dist(p, q, rev_bounds):
    pq, seen = [(get_hamm_dist(p, q), 0, p)], set()
    while pq:
        wt_neg, dist, x = heapq.heappop(pq)
        if x in seen:
            continue
        print(x, dist, wt_neg)
        if x == q:
            assert wt_neg == 0
            return dist
        for (j, i) in rev_bounds:
            y = x[:j] + x[j:i][::-1] + x[i:]
            heapq.heappush(pq, (get_hamm_dist(y, q), dist + 1, y))
        seen.add(x)
    return -1


def get_reversal_dist_q(p, q, rev_bounds):
    queue, seen = deque([(p, get_hamm_dist(p, q), 0)]), {p}

    while queue:
        x, hd, dist = queue.popleft()
        print(x, hd, dist)

        # if x in seen:
        #     continue
        # print(x, dist, hd)

        if x == q:
            return dist

        for (j, i) in rev_bounds:
            y = x[:j] + x[j:i][::-1] + x[i:]
            new_hd = get_hamm_dist(y, q)
            # heapq.heappush(pq, (get_hamm_dist(y, q), dist + 1, y))

            if new_hd <= hd and y not in seen:
                queue.append((y, new_hd, dist + 1))
                seen.add(y)

        # seen.add(x)
    return float("inf")


if __name__ == "__main__":
    # p = (1,2,3,4,5,6,7,8,9,10)
    # q = (1,8,9,3,2,7,6,5,4,10)



    p = (1,2,3,4,5,6,7,8,9,10)
    q = (3,1,5,2,7,4,9,6,10,8)

    p = (3,10,8,2,5,4,7,1,6,9)
    q = (5,2,3,1,7,4,10,8,6,9)
    #
    # p = (8,6,7,9,4,1,3,10,2,5)
    # q = (8,2,7,6,9,1,5,3,10,4)
    #
    # p = (3,9,10,4,1,8,6,7,5,2)
    # q = (2,9,8,5,1,7,3,4,6,10)

    REV_BOUNDS = [(j, i) for i in range(len(p) + 1) for j in range(i - 1)]

    reversal_dist = get_reversal_dist(p, q, REV_BOUNDS)
    # reversal_dist = get_reversal_dist_q(p, q, REV_BOUNDS)
    print(reversal_dist)

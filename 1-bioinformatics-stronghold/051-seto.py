if __name__ == "__main__":
    n = 10
    A = {1, 2, 3, 4, 5}
    B = {2, 8, 5, 10}

    S = {x for x in range(1, n + 1)}    # full set from 1..n

    AuB = A.union(B)            # union
    assert AuB == {1, 2, 3, 4, 5, 8, 10}
    print(AuB)

    AvB = A.intersection(B)     # intersection
    assert AvB == {2, 5}
    print(AvB)

    A_B = A.difference(B)       # A - B
    assert A_B == {1, 3, 4}
    print(A_B)

    B_A = B.difference(A)       # B - A
    assert B_A == {8, 10}
    print(B_A)

    Ac  = S.difference(A)       # S - A
    assert Ac == {8, 9, 10, 6, 7}
    print(Ac)

    Bc  = S.difference(B)       # S - B
    assert Bc == {1, 3, 4, 6, 7, 9}
    print(Bc)

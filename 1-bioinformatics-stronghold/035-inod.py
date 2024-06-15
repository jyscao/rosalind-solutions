if __name__ == "__main__":
    n = 4

    # NOTE: using the hint that a graph with no cycles and N
    #       nodes is a tree precisely when it has n−1 edges,
    #       we have: n+m-1 = (n+3m)/2, where m is the number
    #       of internal nodes; simplifying and solving for m,
    #       we get the expression: m = n - 2

    n_inodes = n - 2
    assert n_inodes == 2

    print(n_inodes)

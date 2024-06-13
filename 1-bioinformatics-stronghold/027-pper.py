if __name__ == "__main__":
    from math import comb, factorial

    # change the inputs below to the given values
    n, k = 94, 8

    # Explanation:
    # * there are n-choose-k ways to pick k-objects from a n-sized collection
    # * each choice of k-objects can be rearranged into k! permutations
    P_nk = comb(n, k) * factorial(k) % 1_000_000
    print(P_nk)

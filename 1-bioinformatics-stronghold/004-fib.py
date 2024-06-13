def get_num_rabbits(n, k):
    a, b = 0, 1
    for _ in range(1, n):
        a, b = b, a * k + b
    return b


if __name__ == "__main__":
    n, k = 5, 3

    n_rab = get_num_rabbits(n, k)
    assert n_rab == 19

    print(n_rab)

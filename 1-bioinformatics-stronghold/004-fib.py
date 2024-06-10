def get_num_rabbits(n, k):
    a, b = 0, 1
    for _ in range(1, n):
        a, b = b, a * k + b
    return b


if __name__ == "__main__":
    n, k = 33, 4     # change these inputs to the given values
    print(get_num_rabbits(n, k))

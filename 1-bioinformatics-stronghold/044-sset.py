if __name__ == "__main__":
    n = 3

    set_size = 2 ** n % 1_000_000
    assert set_size == 8

    print(set_size)

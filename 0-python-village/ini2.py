def calc_hyp(a, b):
    return a * a + b * b


if __name__ == "__main__":
    a, b = 3, 5

    hyp = calc_hyp(a, b)
    assert hyp == 34

    print(hyp)

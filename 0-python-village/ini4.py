def get_sum_of_odds(a, b):
    return sum(x for x in range(a, b + 1) if x % 2 == 1)


if __name__ == "__main__":
    a, b = 100, 200
    print(get_sum_of_odds(a, b))

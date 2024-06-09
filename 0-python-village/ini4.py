def get_sum_of_odds(a, b):
    return sum(x for x in range(a, b + 1) if x % 2 == 1)


if __name__ == "__main__":
    a, b = 4733, 8747    # change these inputs to the given values
    print(get_sum_of_odds(a, b))

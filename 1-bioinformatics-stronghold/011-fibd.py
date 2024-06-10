def get_num_rabbits(n, m):
    nr_by_months = [1] + [0] * (m - 1)          # list holding counts of rabbits by their age
    for _ in range(1, n):
        nr_newborns  = sum(nr_by_months[1:])    # all rabbits >1mo can reproduce
        _ = nr_by_months.pop()                  # these are the rabbits that will die at the end of the current month
        nr_by_months = [nr_newborns] + nr_by_months     # NOTE: this operation can be optimized using collections.deque
    return sum(nr_by_months)


if __name__ == "__main__":
    n, m = 81, 18       # change these inputs to the given values
    print(get_num_rabbits(n, m))

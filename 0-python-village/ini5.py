def get_even_lines(filename):
    with open(filename) as f:
        lines = f.readlines()
    return [line for i, line in enumerate(lines, start=1) if i % 2 == 0]


if __name__ == "__main__":
    # change the input file location below to that on your own filesystem
    filename = "/Users/jyscao/Downloads/rosalind_ini5.txt"
    for line in get_even_lines(filename):
        print(line, end="")

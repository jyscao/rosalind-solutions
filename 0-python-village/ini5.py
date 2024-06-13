def get_even_lines(text):
    return [line for i, line in enumerate(text, start=1) if i % 2 == 0]


if __name__ == "__main__":
    text = """
Bravely bold Sir Robin rode forth from Camelot
Yes, brave Sir Robin turned about
He was not afraid to die, O brave Sir Robin
And gallantly he chickened out
He was not at all afraid to be killed in nasty ways
Bravely talking to his feet
Brave, brave, brave, brave Sir Robin
He beat a very brave retreat
    """.strip().split("\n")

    even_lines = get_even_lines(text)
    assert even_lines == """
Yes, brave Sir Robin turned about
And gallantly he chickened out
Bravely talking to his feet
He beat a very brave retreat
    """.strip().split("\n")

    # # change the input file location below to that on your own filesystem
    # filename = "/Users/jyscao/Downloads/rosalind_ini5.txt"
    # with open(filename) as f:
    #     text = [line.strip() for line in f.readlines()]

    for line in even_lines:
        print(line)

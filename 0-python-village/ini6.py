def get_word_counts(s):
    return Counter(s.split(" "))


if __name__ == "__main__":
    from collections import Counter

    s = "We tried list and we tried dicts also we tried Zen"

    wc = get_word_counts(s)
    example_output = """
and 1
We 1
tried 3
dicts 1
list 1
we 2
also 1
Zen 1
    """
    assert wc == Counter({w: int(c) for (w, c) in
        [line.strip().split(" ") for line in example_output.strip().split("\n")]})

    for w, c in wc.items():
        print(f"{w} {c}")

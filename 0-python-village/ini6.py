def get_word_counts(s):
    from collections import Counter
    return Counter(s.split(" "))


if __name__ == "__main__":
    s = "We tried list and we tried dicts also we tried Zen"
    for w, c in get_word_counts(s).items():
        print(f"{w} {c}")

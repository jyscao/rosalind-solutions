def get_reverse_complement(s):
    complements = {
        "A": "T",
        "C": "G",
        "G": "C",
        "T": "A",
    }
    return "".join(complements[c] for c in s[::-1])


if __name__ == "__main__":
    s = "AAAACCCGGT"

    rev_comp = get_reverse_complement(s)
    assert rev_comp == "ACCGGGTTTT"

    print(rev_comp)

from utils import get_reverse_complement


if __name__ == "__main__":
    s = "AAAACCCGGT"

    rev_comp = get_reverse_complement(s)
    assert rev_comp == "ACCGGGTTTT"

    print(rev_comp)

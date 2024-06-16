from utils import get_reverse_complement


def get_Bk_edge_ls(kp1_mers):
    Bk_edge_ls = set()
    for dna in kp1_mers:
        Bk_edge_ls.add((dna[:-1], dna[1:]))

        dna_rc = get_reverse_complement(dna)
        Bk_edge_ls.add((dna_rc[:-1], dna_rc[1:]))
    return Bk_edge_ls


if __name__ == "__main__":
    kp1_mers = """
TGAT
CATG
TCAT
ATGC
CATC
CATC
    """.strip().split("\n")

    Bk_edge_ls = get_Bk_edge_ls(kp1_mers)
    assert Bk_edge_ls == {("ATC", "TCA"), ("ATG", "TGA"), ("ATG", "TGC"), ("CAT", "ATC"), ("CAT", "ATG"), ("GAT", "ATG"), ("GCA", "CAT"), ("TCA", "CAT"), ("TGA", "GAT")}

    for a, b in Bk_edge_ls:
        print(f"({a}, {b})")

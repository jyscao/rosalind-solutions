def get_rna_from_dna(s):
    return "".join("U" if c == "T" else c for c in s)


if __name__ == "__main__":
    s = "GATGGAACTTGACTACGTAAATT"

    rna = get_rna_from_dna(s)
    assert rna == "GAUGGAACUUGACUACGUAAAUU"

    print(rna)

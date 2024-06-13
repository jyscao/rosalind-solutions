from utils import transcribe_dna


if __name__ == "__main__":
    s = "GATGGAACTTGACTACGTAAATT"

    rna = transcribe_dna(s)
    assert rna == "GAUGGAACUUGACUACGUAAAUU"

    print(rna)

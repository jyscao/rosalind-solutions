from utils import translate_rna


if __name__ == "__main__":
    s = "AUGGCCAUGGCGCCCAGAACUGAGAUCAAUAGUACCCGUAUUAACGGGUGA"

    prot = translate_rna(s)
    assert prot == "MAMAPRTEINSTRING"

    print(prot)

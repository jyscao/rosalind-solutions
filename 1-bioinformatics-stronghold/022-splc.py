from utils import parse_fasta, translate_dna


def remove_introns(segments):
    dna, *introns = segments

    for it in introns:
        start = dna.index(it)
        dna = dna[:start] + dna[start + len(it):]

    return dna


if __name__ == "__main__":
    data = """
>Rosalind_10
ATGGTCTACATAGCTGACAAACAGCACGTAGCAATCGGTCGAATCTCGAGAGGCATATGGTCACATGATCGGTCGAGCGTGTTTCAAAGTTTGCGCCTAG
>Rosalind_12
ATCGGTCGAA
>Rosalind_15
ATCGGTCGAGCGTGT
    """

    spliced_dna = remove_introns(parse_fasta(data))
    protein = translate_dna(spliced_dna)
    assert protein == "MVYIADKQHVASREAYGHMFKVCA"

    print(protein)

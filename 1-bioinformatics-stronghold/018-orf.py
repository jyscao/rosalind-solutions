from utils import parse_fasta
from utils import transcribe_dna, translate_rna, get_reverse_complement


def _get_start_stop_locs(rna):
    starts, stops = [], []
    for i in range(len(rna)):
        if rna[i: i+3] == "AUG":
            starts.append(i)
        if rna[i: i+3] in {"UAA", "UAG", "UGA"}:
            stops.append(i)
    return starts, stops


def get_proteins(rna):
    from itertools import product

    starts, stops = _get_start_stop_locs(rna)

    proteins = set()
    for a, b in product(starts, stops):
        if (b - a) % 3 != 0 or a > b:
            continue
        proteins.add(translate_rna(rna[a:b]))

    return proteins


if __name__ == "__main__":
    data = """
>Rosalind_99
AGCCATGTAGCTAACTCAGGTTACATGGGGATGACCCCGCGACTTGGATTAGAGTCTCTTTTGGAATAAGCCTGAATGATCCGAGTAGCATCTCAG
    """

    dna = parse_fasta(data, single_str=True)
    rna = transcribe_dna(dna)
    rna_rc = transcribe_dna(get_reverse_complement(dna))
    all_proteins = get_proteins(rna).union(get_proteins(rna_rc))
    assert all_proteins == {"MLLGSFRLIPKETLIQVAGSSPCNLS", "M", "MGMTPRLGLESLLE", "MTPRLGLESLLE"}

    for prot in all_proteins:
        print(prot)

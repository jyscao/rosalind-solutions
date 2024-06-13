def get_fasta_segs(data):
    segments, seg_id, curr_seg = {}, None, ""
    for line in data.strip().split("\n") + [">"]:
        if line.startswith(">"):
            if seg_id:
                segments[seg_id] = curr_seg
            seg_id, curr_seg = line[1:], ""
        else:
            curr_seg += line
    return segments


def get_kmers(n):
    if n == 1:
        return "ACGT"

    kmers = []
    for char in "ACGT":
        for sub_kmer in get_kmers(n - 1):
            kmers.append(f"{char}{sub_kmer}")
    return kmers


def get_4mer_counts(dna, lex_pos_4mer):
    counts = [0] * len(lex_pos_4mer)
    for i in range(len(dna) - 4 + 1):   # NOTE: there are n-k+1 overlapping k-mers
        counts[lex_pos_4mer[dna[i: i+4]]] += 1
    return counts


if __name__ == "__main__":
    data = """
>Rosalind_6431
CTTCGAAAGTTTGGGCCGAGTCTTACAGTCGGTCTTGAAGCAAAGTAACGAACTCCACGG
CCCTGACTACCGAACCAGTTGTGAGTACTCAACTGGGTGAGAGTGCAGTCCCTATTGAGT
TTCCGAGACTCACCGGGATTTTCGATCCAGCCTCAGTCCAGTCTTGTGGCCAACTCACCA
AATGACGTTGGAATATCCCTGTCTAGCTCACGCAGTACTTAGTAAGAGGTCGCTGCAGCG
GGGCAAGGAGATCGGAAAATGTGCTCTATATGCGACTAAAGCTCCTAACTTACACGTAGA
CTTGCCCGTGTTAAAAACTCGGCTCACATGCTGTCTGCGGCTGGCTGTATACAGTATCTA
CCTAATACCCTTCAGTTCGCCGCACAAAAGCTGGGAGTTACCGCGGAAATCACAG
    """

    dna, *_ = get_fasta_segs(data).values()
    lex_pos_4mer = {km: i for (i, km) in enumerate(get_kmers(4))}
    counts_4mers = get_4mer_counts(dna, lex_pos_4mer)
    assert counts_4mers == [4,1,4,3,0,1,1,5,1,3,1,2,2,1,2,0,1,1,3,1,2,1,3,1,1,1,1,2,2,5,1,3,0,2,2,1,1,1,1,3,1,0,0,1,5,5,1,5,0,2,0,2,1,2,1,1,1,2,0,1,0,0,1,1,3,2,1,0,3,2,3,0,0,2,0,8,0,0,1,0,2,1,3,0,0,0,1,4,3,2,1,1,3,1,2,1,3,1,2,1,2,1,1,1,2,3,2,1,1,0,1,1,3,2,1,2,6,2,1,1,1,2,3,3,3,2,3,0,3,2,1,1,0,0,1,4,3,0,1,5,0,2,0,1,2,1,3,0,1,2,2,1,1,0,3,0,0,4,5,0,3,0,2,1,1,3,0,3,2,2,1,1,0,2,1,0,2,2,1,2,0,2,2,5,2,2,1,1,2,1,2,2,2,2,1,1,3,4,0,2,1,1,0,1,2,2,1,1,1,5,2,0,3,2,1,1,2,2,3,0,3,0,1,3,1,2,3,0,2,1,2,2,1,2,3,0,1,2,3,1,1,3,1,0,1,1,3,0,2,1,2,2,0,2,1,1]

    print(" ".join(str(c) for c in counts_4mers))

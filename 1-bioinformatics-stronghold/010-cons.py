def get_profile_mat(data):
    from collections import Counter

    segments, curr_seg = [], ""
    for line in data.strip().split("\n") + [">"]:
        if line.startswith(">"):
            if curr_seg:
                segments.append(curr_seg)
            curr_seg = ""
        else:
            curr_seg += line

    col_counts = []
    for col_nucleotides in zip(*segments):
        nc = Counter(col_nucleotides)
        for n in "ACGT":
            nc[n] += 0     # this forces 0-count bases to also appear
        col_counts.append([cnt for (_, cnt) in sorted(nc.items())])

    return list(zip(*col_counts))


def get_consensus_string(profile_mat):
    cs, nucs = "", "ACGT"
    for col in zip(*profile_mat):
        _, pos = max((cnt, idx) for idx, cnt in enumerate(col))
        cs += nucs[pos]
    return cs


if __name__ == "__main__":
    data = """
>Rosalind_1
ATCCAGCT
>Rosalind_2
GGGCAACT
>Rosalind_3
ATGGATCT
>Rosalind_4
AAGCAACC
>Rosalind_5
TTGGAACT
>Rosalind_6
ATGCCATT
>Rosalind_7
ATGGCACT
    """

    profile_mat = get_profile_mat(data)
    assert profile_mat == [(5,1,0,0,5,5,0,0),(0,0,1,4,2,0,6,1),(1,1,6,3,0,1,0,0),(1,5,0,0,0,1,1,6)]

    consensus_string = get_consensus_string(profile_mat)
    assert consensus_string == "ATGCAACT"

    print(consensus_string)
    for i, pos_freqs in enumerate(profile_mat):
        print(f"{'ACGT'[i]}: {' '.join(str(f) for f in pos_freqs)}")

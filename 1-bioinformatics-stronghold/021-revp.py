def get_fasta_segs(data):
    segments, seg_id, curr_seg = {}, None, ""
    for line in data.strip().split("\n") + [">"]:
        if line.startswith(">"):
            if seg_id: segments[seg_id] = curr_seg
            seg_id, curr_seg = line[1:], ""
        else:
            curr_seg += line
    return segments


# NOTE: this is adapted from the expand-around center O(n^2) algorithm described here - https://en.wikipedia.org/wiki/Longest_palindromic_substring#Slower_algorithm
#       while using the reverse complement palindrome condition; 
#       solution to LC problem "5. Longest Palindromic Substring" also used for reference - https://leetcode.com/problems/longest-palindromic-substring
def _get_rev_palindrome_centers(dna):
    comps = {"A": "T", "C": "G", "G": "C", "T": "A", "|": "|"}

    dna_ = "|" + "|".join(list(dna)) + "|"
    n_ = len(dna_)

    rp_radii = [0 for _ in range(n_)]
    for C in range(n_):
        R, a, b = 0, C - 1, C + 1
        while a >= 0 and b < n_ and dna_[a] == comps[dna_[b]]:
            R += 1
            a -= 1
            b += 1
            rp_radii[C] = R
    return [r for i, r in enumerate(rp_radii) if i % 2 == 0]


def get_rev_palindrome_locs(dna):
    rp_centers = _get_rev_palindrome_centers(dna)

    rps = []
    for C, R in enumerate(rp_centers):
        idx, len = C - R // 2, R
        while len >= 4:
            if 4 <= len <= 12:
                rps.append((idx + 1, len))
            idx += 1
            len -= 2

    return rps


if __name__ == "__main__":
    # change the input data below to the given value
    data = """
>Rosalind_4252
CGCGGTCCTATCTCCTATTGGCACTCAGCCCCTTACAAGACAAGCCCGCAGTGCGGTCTC
CAAGGTGCCTCAGCACTGATTTTTGAGACCTTTAAGGGCCCTGCAAAGTGATCCTTTTGA
GGGCAGGGGCATGCTGGCCCTCTCTGATCGGGGCTAGTTCATTCGGGTATGAGGAGGCGC
CTAACTGTACGGCGCATGTGTGTAAACGTCATAACGAGGATAATAGACGCTTAGGCTGAG
ATTACGTATAGCACGGTTTGGCTCCAGCAAGAGCCGCGGAATACAAATAAAGTACTTTTG
AACAAGATGCACGGCGGAAGATCGAACTAGACACCTATCGGGAGGACATGATTACCTACA
GCAGCGCATCCAACCCTGGATGCTGAAGCAGTGATAGGGGCTGCAAGAGGCATATAGTGG
CGTCAACCCATGCATGGGGCCGGCCGATTGTGCCAAACCAACATACTGTATTCCCTCAGC
TTGATTGAGCGGGCACTACCCTTTCGGGACTGGCGTCGATGAGCCTATTATTAAAATACC
TGGTGAACGGTGCGTTCATTCCGCATTGAAGTTCTGCCTGACCCGTCTTGTGAGCAAGCT
TCGAAATGGTATATAAGGGTTCTTGCCAGGCAGATGGGCCGGCTTACTGACGCAATCCAT
CACTTTGGAGGCGCCTGTCCGACATAGTGTGTGAATACCGCATCGAGGGAAGTTTCGCCA
TGACCATGTCATAGAACGGATGCAGTGCCGAATCAAGACGGCTCAATCACTGGTCGTCCA
ACAAGAGATCGTTGCCTGGCAGGAACGTGTCACCTGGTACATTATGTACTACCGTGTAAT
TCTCGCATCCGAGCTATGTTCGCG
    """
    dna, *_ = get_fasta_segs(data).values()
    for idx, len in get_rev_palindrome_locs(dna):
        print(idx, len)

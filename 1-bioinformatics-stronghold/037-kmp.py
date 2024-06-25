from utils import parse_fasta


# NOTE: the function below is directly based on the implementation in this article - https://cp-algorithms.com/string/prefix-function.html#implementation
def get_lps_array(dna):
    n = len(dna)
    lps = [0] * n

    for i in range(1, n):
        j = lps[i-1]
        while j > 0 and dna[i] != dna[j]:
            j = lps[j-1]
        if dna[i] == dna[j]:
            lps[i] = j + 1

    return lps


if __name__ == "__main__":
    data = """
>Rosalind_87
CAGCATGGTATCACAGCAGAG
    """

    dna = parse_fasta(data, single_str=True)

    lps_array = get_lps_array(dna)
    assert lps_array == [0,0,0,1,2,0,0,0,0,0,0,1,2,1,2,3,4,5,3,0,0]

    print(" ".join(str(x) for x in lps_array))

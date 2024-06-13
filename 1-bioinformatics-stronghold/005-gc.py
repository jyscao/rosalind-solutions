def get_highest_gc(data):
    from collections import Counter

    segs_2_gcp, curr_seg, curr_counts = {}, None, Counter()
    for line in data.strip().split("\n") + [">"]:
        if line.startswith(">"):
            if curr_seg:
                segs_2_gcp[curr_seg] = (curr_counts["G"] + curr_counts["C"]) / curr_counts.total() * 100
            curr_seg, curr_counts = line[1:], Counter()
        else:
            curr_counts += Counter(line)

    return max(segs_2_gcp.items(), key=lambda x: x[1])


if __name__ == "__main__":
    data = """
    >Rosalind_6404
CCTGCGGAAGATCGGCACTAGAATAGCCAGAACCGTTTCTCTGAGGCTTCCGGCCTTCCC
TCCCACTAATAATTCTGAGG
>Rosalind_5959
CCATCGGTAGCGCATCCTTAGTCCAATTAAGTCCCTATCCAGGCGCTCCGCCGAAGGTCT
ATATCCATTTGTCAGCAGACACGC
>Rosalind_0808
CCACCCTCGTGGTATGGCTAGGCATTCAGGAACCGGAGAACGCTTCAGACCAGCCCGGAC
TGGGAACCTGCGGGCAGTAGGTGGAAT
    """

    sid, gcp = get_highest_gc(data)
    assert sid == "Rosalind_0808" and abs(gcp - 60.919540) < 0.001

    print(f"{sid}\n{gcp}")

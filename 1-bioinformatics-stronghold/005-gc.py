from utils import parse_fasta


def get_highest_gc(labeled_segs):
    from collections import Counter

    seg_base_counts = {seg_id: Counter(seg_data)
        for (seg_id, seg_data) in labeled_segs.items()}

    seg_gcps = {seg_id: (seg_cnt["G"] + seg_cnt["C"]) / seg_cnt.total() * 100
        for (seg_id, seg_cnt) in seg_base_counts.items()}

    return max(seg_gcps.items(), key=lambda x: x[1])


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

    sid, gcp = get_highest_gc(parse_fasta(data, load_as_dict=True))
    assert sid == "Rosalind_0808" and abs(gcp - 60.919540) < 0.001

    print(f"{sid}\n{gcp}")

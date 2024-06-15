from utils import parse_fasta, get_reverse_complement


def partition_reads(segments):
    from collections import Counter

    sc = Counter(segments)

    corrects, incorrects = set(), []
    for seg, cnt in sc.items():
        if seg in corrects:
            continue

        seg_rc = get_reverse_complement(seg)
        if cnt >= 2 or cnt == 1 and seg_rc in sc:
            corrects.update({seg, seg_rc})
        else:
            incorrects.append(seg)

    return incorrects, corrects


def get_corrections(incorrects, corrects):
    from itertools import product

    corrections, fixed = [], set()
    for incorr, corr in product(incorrects, corrects):
        if incorr in fixed:
            continue

        diff = 0
        for (x, y) in zip(incorr, corr):
            if x != y:
                diff += 1
                if diff > 1:
                    break
        else:
            corrections.append((incorr, corr))
            fixed.add(incorr)

    return corrections


if __name__ == "__main__":
    data = """
>Rosalind_52
TCATC
>Rosalind_44
TTCAT
>Rosalind_68
TCATC
>Rosalind_28
TGAAA
>Rosalind_95
GAGGA
>Rosalind_66
TTTCA
>Rosalind_33
ATCAA
>Rosalind_21
TTGAT
>Rosalind_18
TTTCC
    """

    segments = parse_fasta(data)
    incorrects, corrects = partition_reads(segments)
    corrections = get_corrections(incorrects, corrects)
    assert corrections == [("TTCAT", "TTGAT"), ("GAGGA", "GATGA"), ("TTTCC", "TTTCA")]

    for incorr, corr in corrections:
        print(f"{incorr}->{corr}")

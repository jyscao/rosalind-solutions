from utils import parse_fasta


def get_segs_by_affix(labeled_segs, k):
    from collections import defaultdict
    prefix_segs, suffix_segs = defaultdict(list), defaultdict(list)
    for seg_id, seg_data in labeled_segs.items():
        prefix, suffix = seg_data[:k], seg_data[-k:]
        prefix_segs[prefix].append(seg_id)
        suffix_segs[suffix].append(seg_id)
    return prefix_segs, suffix_segs


def get_connected_segs(prefix_segs, suffix_segs):
    from itertools import product
    connected_segs = []
    for sfx, sfx_segs in suffix_segs.items():
        for pfx, pfx_segs in prefix_segs.items():
            if sfx == pfx:
                for s1, s2 in product(sfx_segs, pfx_segs):
                    if s1 != s2:
                        connected_segs.append((s1, s2))
    return connected_segs


if __name__ == "__main__":
    data = """
>Rosalind_0498
AAATAAA
>Rosalind_2391
AAATTTT
>Rosalind_2323
TTTTCCC
>Rosalind_0442
AAATCCC
>Rosalind_5013
GGGTGGG
    """

    pfx_segs3, sfx_segs3 = get_segs_by_affix(parse_fasta(data, load_as_dict=True), 3)
    connected_segs = get_connected_segs(pfx_segs3, sfx_segs3)
    assert connected_segs == [("Rosalind_0498", "Rosalind_2391"), ("Rosalind_0498", "Rosalind_0442"), ("Rosalind_2391", "Rosalind_2323")]

    for s1, s2 in connected_segs:
        print(f"{s1} {s2}")

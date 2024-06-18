def _get_prefix_mapping(segments):
    pfxs = {}
    for kmer in segments:
        pfxs[kmer[:-1]] = kmer
    return pfxs


def get_circular_superstring(segments):
    pfxs, curr_seg = _get_prefix_mapping(segments), segments[0]
    ss, checked = curr_seg[-1], {curr_seg}
    while len(checked) != len(segments):
        curr_seg = pfxs[curr_seg[1:]]
        ss += curr_seg[-1]
        checked.add(curr_seg)
    return ss


def get_rotated_permutations(segment):
    seen = set()
    while segment not in seen:
        seen.add(segment)
        segment = f"{segment[-1]}{segment[:-1]}"
    return seen


if __name__ == "__main__":
    segments = """
ATTAC
TACAG
GATTA
ACAGA
CAGAT
TTACA
AGATT
    """.strip().split("\n")

    circular_superstring = get_circular_superstring(segments)
    assert circular_superstring in get_rotated_permutations("GATTACA")

    print(circular_superstring)

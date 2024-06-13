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


def get_subseq_pos(s, t):
    pos, j = [], 0
    for i, c in enumerate(s):
        if c == t[j]:
            pos.append(i + 1)   # +1 to make the positions 1-indexed
            j += 1
        if j == len(t):
            break
    return pos


if __name__ == "__main__":
    data = """
>Rosalind_14
ACGTACGTGACG
>Rosalind_18
GTA
    """
    s, t = get_fasta_segs(data).values()
    ssq_pos = get_subseq_pos(s, t)
    assert ssq_pos == [3,4,5]

    print(" ".join(str(i) for i in ssq_pos))

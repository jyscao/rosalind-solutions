def _get_seq_prob_given_GCp(s, GCp):
    p_at, p_gc = (1-GCp)/2, GCp/2
    base_ps = {"A": p_at, "C": p_gc, "G": p_gc, "T": p_at}
    p = 1
    for b in s:
        p *= base_ps[b]
    return p


def calc_evs(n, s, GCps):
    # NOTE: review explanation - https://rosalind.info/problems/eval/explanation/
    n_substrs = n - len(s) + 1     # the num of distinct substrings to check
    return [n_substrs * _get_seq_prob_given_GCp(s, gcp) for gcp in GCps]


if __name__ == "__main__":
    n, s, GCps = 10, "AG", [0.25, 0.5, 0.75]

    evs = calc_evs(n, s, GCps)
    assert all(abs(ev - ex) < 0.001 for (ev, ex) in zip(evs, [0.422, 0.563, 0.422]))

    print(" ".join(str(ev) for ev in evs))

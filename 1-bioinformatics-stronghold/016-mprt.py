def fetch_fasta_data(uniprot_id):
    import requests
    url = f"https://rest.uniprot.org/uniprotkb/{uniprot_id}.fasta"
    r = requests.get(url)
    return r.text


def get_fasta_segs(data):
    segments, seg_id, curr_seg = {}, None, ""
    for line in data.strip().split("\n") + [">"]:
        if line.startswith(">"):
            if seg_id: segments[seg_id] = curr_seg
            seg_id, curr_seg = line[1:], ""
        else:
            curr_seg += line
    return segments


def get_n_glycosylation_motif_locs(prot_s):
    locs, N = [], len(prot_s)
    for i, c in enumerate(prot_s):
        if c == "N" and i < N - 3:
            x, y, z = prot_s[i+1], prot_s[i+2], prot_s[i+3]
            if x != "P" and y in "ST" and z != "P":
                locs.append(i + 1)
    return locs


if __name__ == "__main__":
    # change the input data below to the given value
    data = """
Q9LHF1
P00743_FA10_BOVIN
P00744_PRTZ_BOVIN
P02725_GLP_PIG
P22457_FA7_BOVIN
P11279_LMP1_HUMAN
Q1LI56
Q28409
A4TEW1
P01047_KNL2_BOVIN
P81448_EMBP_CRIGR
P01215_GLHA_HUMAN
Q82ZQ1
P05155_IC1_HUMAN
    """

    for pid_raw in data.strip().split("\n"):
        fasta_data = fetch_fasta_data(pid_raw.split("_")[0])
        prot_s, *_ = get_fasta_segs(fasta_data).values()

        if locs := get_n_glycosylation_motif_locs(prot_s):
            print(pid_raw)
            print(" ".join(str(p) for p in locs))

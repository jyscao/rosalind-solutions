from bisect import bisect_left


def get_aa_by_mass_diff(mass_diff):
    aa_mass = {"A": 71.03711, "C": 103.00919, "D": 115.02694, "E": 129.04259, "F": 147.06841, "G": 57.02146, "H": 137.05891, "I": 113.08406, "K": 128.09496, "L": 113.08406, "M": 131.04049, "N": 114.04293, "P": 97.05276, "Q": 128.05858, "R": 156.10111, "S": 87.03203, "T": 101.04768, "V": 99.06841, "W": 186.07931, "Y": 163.06333}
    ms, aas = zip(*sorted((am, aa) for (aa, am) in aa_mass.items()))

    idx = bisect_left(ms, mass_diff)
    mdiff_l  = abs(mass_diff - ms[idx-1]) if (idx > 0) else float("inf")
    mdiff_r = abs(mass_diff - ms[idx]) if (idx < len(ms)) else float("inf")

    return aas[idx-1] if (mdiff_l <= mdiff_r) else aas[idx]


def infer_protein(pfx_spec):
    prot = ""
    for i in range(1, len(pfx_spec)):
        prot += get_aa_by_mass_diff(pfx_spec[i] - pfx_spec[i-1])
    return prot


if __name__ == "__main__":
    data = """
3524.8542
3710.9335
3841.974
3970.0326
4057.0646
    """

    prefix_spectrum = [float(md) for md in data.strip().split("\n")]

    protein = infer_protein(prefix_spectrum)
    assert protein == "WMQS"

    print(protein)

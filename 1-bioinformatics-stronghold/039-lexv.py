from functools import cache


@cache
def get_var_len_lex_strs(n):
    if n == 1:
        return alphabet

    vlen_ls = []
    for char in alphabet:
        vlen_ls.append(char)
        for sub_kmer in get_var_len_lex_strs(n - 1):
            vlen_ls.append(f"{char}{sub_kmer}")
    return vlen_ls


if __name__ == "__main__":
    alphabet, n = "D N A".split(" "), 3

    var_len_ls = get_var_len_lex_strs(n)
    assert var_len_ls == ["D","DD","DDD","DDN","DDA","DN","DND","DNN","DNA","DA","DAD","DAN","DAA","N","ND","NDD","NDN","NDA","NN","NND","NNN","NNA","NA","NAD","NAN","NAA","A","AD","ADD","ADN","ADA","AN","AND","ANN","ANA","AA","AAD","AAN","AAA"]

    print("\n".join(s for s in var_len_ls))

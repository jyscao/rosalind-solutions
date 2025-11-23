def get_p_exactly_n_heteros_of_T(T, n):
    from math import comb

    p = 0.25    # the prob of a single offspring having AaBb genotype at all generations
    # NOTE: The key insight above is that for a single trait, crossing any genotype
    #       w/ a heterozygote will produce heterozygotes w/ p=1/2: i.e. AAxAa, AaxAa
    #       & aaxAa all produce Aa w/ p=1/2; the same applies to the other trait Bb.
    #       Thus AaBb offspring will be produced w/ p=(1/2)^2=1/4, when any genotype
    #       is mated w/ a heterozygote AaBb individual, as is stated in the question

    C_Tn = comb(T, n)       # num of ways of choosing n AaBb-offspring from a total of T
    p_n_hetero = p ** n     # probability of having exactly n AaBb-genotyped offspring
    p_non_hetero = (1 - p) ** (T - n)   # prob of exactly T-n individuals not being AaBb
    return C_Tn * p_n_hetero * p_non_hetero


def get_at_least_N_heteros_at_gen_k(k, N):
    prob, T = 0, 2 ** k     # number of total individuals at generation-k
    for n in range(N, T + 1):
        prob += get_p_exactly_n_heteros_of_T(T, n)
    return prob
    # return sum(get_p_exactly_n_heteros_of_T(T, n) for n in range(N, T + 1))


if __name__ == "__main__":
    k, N = 2, 1

    prob = get_at_least_N_heteros_at_gen_k(k, N)
    assert abs(prob - 0.684) < 0.001

    print(prob)


# TODO: review & understand official explanation/solution (https://rosalind.info/problems/lia/explanation/),
#       and solve using their higher-level mathematical idea of using a CDF
# TODO: plot the results for samples of k, as a function of a varying N; then blog

# TODO: as a follow-up, try and find the probability of at least N individuals of
#       any arbitrary genotype (not necessarily AaBb both heterozygotes); here we
#       cannot assume the probability of producing offspring of the given genotype
#       to be constant (unlike 1/4 for AaBb) for all possible mating pairs

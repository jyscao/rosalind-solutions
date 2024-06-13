from functools import cache

# NOTE: using @cache appears to be able to reduce the execution time to ~30% of
#       the uncached code; but b/c the substructure of the permutations don't
#       overlap significantly, caching doesn't remove the main bottleneck
@cache
def build_perms(nums):
    if len(nums) == 0:
        return [()]

    perms = []
    for i, x in enumerate(nums):
        for rest in build_perms(nums[:i] + nums[i+1:]):
            perms.append((x,) + rest)
    return perms


if __name__ == "__main__":
    n = 3

    permutations = build_perms(tuple(range(1, n + 1)))
    assert len(permutations) == 6 and permutations == [(1,2,3),(1,3,2),(2,1,3),(2,3,1),(3,1,2),(3,2,1)]

    print(len(permutations))
    for perm in permutations:
        print(" ".join(str(x) for x in perm))

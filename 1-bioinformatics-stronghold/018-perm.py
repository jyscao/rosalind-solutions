def build_perms(nums):
    if len(nums) == 1:
        return [nums]

    perms = []
    for i, x in enumerate(nums):
        for rest in build_perms(nums[:i] + nums[i+1:]):
            perms.append([x] + rest)
    return perms


if __name__ == "__main__":
    # change the input below to the given value
    n = 7
    permutations = build_perms(list(range(1, n + 1)))
    print(len(permutations))
    for perm in permutations:
        print(" ".join(str(x) for x in perm))

def build_perms_signed(nums):
    if len(nums) == 0:
        return [()]

    perms = []
    for i, x in enumerate(nums):
        for rest in build_perms_signed(nums[:i] + nums[i+1:]):
            perms.append((-x,) + rest)
            perms.append((x,) + rest)
    return perms


if __name__ == "__main__":
    # change the input below to the given value
    n = 6
    signed_perms = build_perms_signed(tuple(range(1, n + 1)))
    print(len(signed_perms))
    for sp in signed_perms:
        print(" ".join(str(x) for x in sp))

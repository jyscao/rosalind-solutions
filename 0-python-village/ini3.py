def get_str_slice(s, a, b, c, d):
    return f"{s[a: b+1]} {s[c: d+1]}"


if __name__ == "__main__":
    s = "HumptyDumptysatonawallHumptyDumptyhadagreatfallAlltheKingshorsesandalltheKingsmenCouldntputHumptyDumptyinhisplaceagain."
    a, b, c, d = 22, 27, 97, 102

    sliced = get_str_slice(s, a, b, c, d)
    assert sliced == "Humpty Dumpty"

    print(sliced)

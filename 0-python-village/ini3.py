def get_str_slice(s, a, b, c, d):
    return f"{s[a: b+1]} {s[c: d+1]}"


if __name__ == "__main__":
    # change the inputs below to the given values
    s = "kbmoyt4hjPQaQJlb2AAuKB3yVENeGFSDiRKSzkiyVV2XyE5nQLZFiQZ5rtg9u531fS600vq3XJlfZiphiusYFGClJXLbnpYQjBxL2HYBTAo14hsOqqjHYhcnSFV07x6RBaQpalbopillosumADaSBktboCd50qIn6kwg6AlknUbaVgc5."
    a, b, c, d = 76, 82, 132, 143
    print(get_str_slice(s, a, b, c, d))

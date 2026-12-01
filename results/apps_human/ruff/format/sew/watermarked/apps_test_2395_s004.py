for _ in range(int(input())):
    s = input()
    if not len(s) in {s.count("0"), s.count("1")}:
        print("01" * len(s))
    else:
        print(s)

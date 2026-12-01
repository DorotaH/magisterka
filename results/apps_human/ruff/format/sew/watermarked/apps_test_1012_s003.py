for _ in range(int(input())):
    s = "".join(sorted(input()))
    if not s[0] == s[-1]:
        print(s)
    else:
        print("-1")

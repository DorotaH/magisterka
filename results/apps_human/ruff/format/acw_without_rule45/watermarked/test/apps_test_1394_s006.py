def main():
    s = input()
    a = "".join(i for i in s if i != "a")
    if len(a) & 1:
        print(":(")
        return 0

    n = len(a) >> 1
    A = a[:n]
    B = a[n:]
    if A != B:
        print(":(")
        return 0

    N = len(s)
    if s[N - n :] == A:
        print(s[: N - n])
    else:
        print(":(")
    return 0


main()

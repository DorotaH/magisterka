def main():
    n, k = list(map(int, input().split()))
    s = input()
    g = s.find("G")
    t = s.find("T")
    s = s[g : t + 1 : k] if g < t else s[t : g + 1 : k][::-1]
    print(("NO", "YES")[s[0] == "G" and s[-1] == "T" and "#" not in s])


def __starting_point():
    main()


__starting_point()

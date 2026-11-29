def readinput():
    return input()


def main(s):
    if s[0] != 'A':
        return 'WA'
    # print(s)
    # print(s[2:-1])
    if s[2:-1].count('C') != 1:
        return 'WA'
    ls = s.lower()
    count = sum(bool(c != ls[i])
            for i, c in enumerate(s))
    return 'WA' if count != 2 else 'AC'


def __starting_point():
    s = readinput()
    ans = main(s)
    print(ans)


__starting_point()

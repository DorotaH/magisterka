def readinput():
    return input()


def main(s):
    return "No" if s in ["AAA", "BBB"] else "Yes"


def __starting_point():
    s = readinput()
    ans = main(s)
    print(ans)


__starting_point()

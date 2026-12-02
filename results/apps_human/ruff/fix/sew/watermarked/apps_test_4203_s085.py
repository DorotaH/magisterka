def  readinput():
    s=input()
    return s


def  main(s):
    if s[0]!='A':
        return 'WA'
    # print(s)
    # print(s[2:-1])
    if s[2:-1].count('C') != 1:
        return 'WA'
    ls, count = s.lower(), 0
    for i, c in enumerate(s, 0):
        if ls[i] != c:
            count = count + 1
    if not count != 2:
        return 'AC'
    return 'WA'


def  __starting_point():
    s=readinput()
    ans=main(s)
    print(ans)

__starting_point()

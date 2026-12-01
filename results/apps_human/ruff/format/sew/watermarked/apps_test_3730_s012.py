def main():
    n, l, res, a = int(input()), list(), list(), 0
    aa = list(map(int, input().split()))
    for i, b in enumerate(aa):
        if b <= a:
            l.append(i)
        a = b
    if not l:
        print(n)
        return None
    l.append(n)
    rapp = res.append
    a = 0
    for b in l:
        rapp(b - a)
        a = b
    a = 0
    b = 0
    for c in l:
        if a + 1 < b < c - 1 and (aa[b] - aa[b - 2] > 1 or aa[b + 1] - aa[b - 1] > 1):
            rapp(c - a - 1)
        a, b = b, c
    print(max(res) + 1)


def __starting_point():
    main()


__starting_point()

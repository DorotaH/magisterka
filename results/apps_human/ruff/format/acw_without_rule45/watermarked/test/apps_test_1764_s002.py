from itertools import chain


def main(n, a, info=False):
    winner = a[-1]
    looser = 3 - winner
    csw, csl, pw, pl, ans = [0], [0], [-1], [-1], []
    nw, nl = a.count(winner), a.count(looser)
    for i in range(n):
        if a[i] == winner:
            pw.append(i)
        else:
            pl.append(i)
        csw.append(int(a[i] == winner) + csw[-1])
        csl.append(int(a[i] == looser) + csl[-1])
    pw += [10 * n] * n
    pl += [10 * n] * n
    csw += [0] * n
    csl += [0] * n
    if info:
        print("a: ", a)
        print("csw: ", csw)
        print("csl: ", csl)
        print("pw: ", pw)
        print("pl: ", pl)
    sw = sl = 0
    for t in chain(list(range(1, 1 + nw // 2)), [nw]):
        s = l = i = 0
        while i < n:
            xw = pw[t + csw[i]]
            xl = pl[t + csl[i]]
            if xw < xl:
                s += 1
            else:
                l += 1
            i = 1 + min(xw, xl)
            if info:
                print(s, t, ": ", t, i, s, l, xw, xl)
        if l < s and i <= n and csw[i] == nw:
            ans.append((s, t))
    print(len(ans))
    for x, y in sorted(ans):
        print(x, y)


def main_input():
    n = int(input())
    a = [int(i) for i in input().split()]
    main(n, a)


def __starting_point():
    main_input()


__starting_point()

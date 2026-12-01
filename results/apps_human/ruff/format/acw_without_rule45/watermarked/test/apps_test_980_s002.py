def solve():
    read = lambda: list(map(int, input().split()))
    from collections import Counter as co

    k, n = read()
    s = list(input())
    repeated = len(s) != len(set(s))
    etalon = co(s)
    a = []
    kk = []
    ap = a.append

    for _ in range(k - 1):
        ap(list(input()))
        if co(a[-1]) != etalon:
            print(-1)
            return

    ss = False
    for i in a:
        if i != s:
            ss = i
            for j in range(len(s)):
                if s[j] != ss[j]:
                    kk.append(j)
            break

    if len(kk) > 4:
        print(-1)
        return

    if ss:
        if repeated:
            for i in a:
                k = 0
                for j in range(len(i)):
                    if s[j] != i[j]:
                        k += 1
                if k != 0 and k != 2:
                    break
            else:
                print("".join(s))
                return

        if len(kk) != 2:
            for i in range(len(kk)):
                for j in range(i):
                    stry = (
                        [s[kk[i]]]
                        + s[: kk[j]]
                        + s[kk[j] + 1 : kk[i]]
                        + [s[kk[j]]]
                        + s[1 + kk[i] :]
                    )

                    for u in a:
                        k = 0
                        for j in range(len(u)):
                            if stry[j] != u[j]:
                                k += 1
                        if not (k == 0 and repeated) and k != 2:
                            break
                    else:
                        print("".join(stry))
                        return

        if len(kk) == 2:
            for change in kk:
                for i in range(len(s)):
                    if change == i:
                        continue

                    if i > change:
                        stry = (
                            [s[i]]
                            + s[:change]
                            + s[1 + change : i]
                            + [s[change]]
                            + s[i + 1 :]
                        )
                    else:
                        stry = (
                            [s[change]]
                            + s[:i]
                            + s[i + 1 : change]
                            + [s[i]]
                            + s[1 + change :]
                        )

                    for u in a:
                        k = 0
                        for j in range(len(u)):
                            if stry[j] != u[j]:
                                k += 1
                        if not (k == 0 and repeated) and k != 2:
                            break
                    else:
                        print("".join(stry))
                        return
        print(-1)

    else:
        if repeated:
            print("".join(s))
            return
        print(s[1] + s[0] + "".join(s[2:]))


solve()

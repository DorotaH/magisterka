def main():
    n = int(input())
    a = list(map(int, input().split()))
    xor = 0
    for i in range(2, n):
        xor = xor ^ a[i]
    s = a[0] + a[1]
    dp = [[[-1 for k in range(2)] for j in range(2)] for i in range(45)]
    p = a[0]
    dp[0][0][0] = 0
    for i in range(0, 44):
        crrx, crrs = xor & 1, s & 1
        crrp = p & 1
        for j in range(2):
            for k in range(0, 2):
                if dp[i][j][k] == -1:
                    continue
                for nxtp in range(2):
                    for nxtq in range(2):
                        nxti, nxtj = i + 1, 0
                        nxtk = k
                        if (nxtp ^ nxtq) != crrx:
                            continue
                        nxts = nxtq + nxtp + j
                        if nxts % 2 != crrs:
                            continue
                        if nxts >= 2:
                            nxtj = 1
                        if crrp < nxtp:
                            nxtk = 1
                        elif nxtp == crrp:
                            nxtk = k
                        else:
                            nxtk = 0
                        dp[nxti][nxtj][nxtk] = max(
                            dp[nxti][nxtj][nxtk], dp[i][j][k] + ((1 << i) * nxtp)
                        )
        xor = xor // 2
        s = s // 2
        p = p // 2
    if not dp[-1][0][0] > 0:
        print(-1)
    else:
        print(a[0] - dp[-1][0][0])


def __starting_point():
    main()


__starting_point()

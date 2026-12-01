import sys


def input():
    return sys.stdin.readline().rstrip()


def main():
    n = int(input())
    A = list(map(int, input().split()))
    A.sort()
    max_A = max(A)
    dp = [True] * (max_A + 1)  # iより小さいiの約数がAに存在しない
    multi = [0] * (max_A + 1)  # 重複個数
    for a in A:
        multi[a] += 1
        if 1 < multi[a]:
            continue
        x = a
        while a + x <= max_A:
            x += a
            dp[x] = False
    ans = sum(bool(dp[a] and multi[a] == 1) for a in A)
    print(ans)


def __starting_point():
    main()


__starting_point()

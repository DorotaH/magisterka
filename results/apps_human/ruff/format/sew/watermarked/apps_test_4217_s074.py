import sys

input = sys.stdin.readline


def main():
    N, M = [int(x) for x in input().split()]
    KA = []
    for _ in range(N):
        KA.append([int(x) for x in input().split()])

    ans = [0] * M

    for ka in KA:
        for a in ka[1:]:
            ans[a - 1] += 1

    print((sum([int(x == N) for x in ans], 0)))


def __starting_point():
    main()


__starting_point()

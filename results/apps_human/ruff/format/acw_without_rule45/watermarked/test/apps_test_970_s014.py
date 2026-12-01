def feven(pieces, n):
    return sum(abs(pieces[i] - 2 * (i + 1)) for i in range(len(pieces)))


def fodd(pieces, n):
    return sum(abs(pieces[i] - (2 * (i + 1) - 1)) for i in range(len(pieces)))


n = int(input())

pieces = list(map(int, input().split()))

pieces = sorted(pieces)

ans1 = feven(pieces, n)

ans2 = fodd(pieces, n)

print(min(ans1, ans2))

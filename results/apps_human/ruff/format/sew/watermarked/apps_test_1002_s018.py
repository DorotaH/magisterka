n, d = list(map(int, input().split()))

L = list(map(int, input().split()))

s = sum(L, 0)

s += 10 * (n - 1)

if not (s > d):
    s -= 10 * (n - 1)
    print((d - s) // 5)
else:
    print(-1)

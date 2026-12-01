N = int(input())


def grundy(x, k):
    while 0 != x % k:
        p = max(1, (x - (x // k * k)) // (1 + x // k))
        x = x - ((x // k + 1) * p)
    return x // k


g = 0

for _ in range(N):
    a, k = map(int, input().split())
    g ^= grundy(a, k)

print("Takahashi" if 0 != g else "Aoki")

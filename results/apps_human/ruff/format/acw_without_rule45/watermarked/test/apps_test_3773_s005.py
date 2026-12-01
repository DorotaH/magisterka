N = int(input())
g = 0
for _ in range(N):
    x, k = map(int, input().split())
    while x % k != 0:
        x = x - (1 + x // k) * max(1, (x - k * x // k) // (1 + x // k))
    g ^= x // k
print("Takahashi" if g != 0 else "Aoki")

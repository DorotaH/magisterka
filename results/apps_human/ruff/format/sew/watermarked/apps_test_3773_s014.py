N = int(input())
grundy = 0
for i in range(0, N):
    a, k = list(map(int, input().split()))
    while a % k:
        p, q = divmod(a, k)
        a -= (1 + p) * ((p + q) // (1 + p))
    grundy ^= a // k
print(("Takahashi" if grundy else "Aoki"))

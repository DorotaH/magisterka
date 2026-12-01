N = int(input())
grundy = 0
for _ in range(N):
    a, k = list(map(int, input().split()))
    while a % k:
        p, q = divmod(a, k)
        a -= (1 + p) * ((q + p) // (1 + p))
    grundy ^= a // k
print(('Takahashi' if grundy else 'Aoki'))

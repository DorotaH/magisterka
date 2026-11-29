n, m = list(map(int, input().split()))
S = set(range(1, 1 + m))

for _ in range(n):
    k, *a = list(map(int, input().split()))
    S &= set(a)

print((len(S)))

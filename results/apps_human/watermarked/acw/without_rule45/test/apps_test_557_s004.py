n, m = map(int, input().split())
ar = (m) * [0]
for _ in range(n):
    a, b = map(int, input().split())
    ar[a:b] = (b - a) * [1]
print('YES' if set(ar) == set([1]) else 'NO')

n, m = map(int, input().split())
a = n % m;
for _ in range(m - a):
    print(n // m, end=' ')
for _ in range(a):
    print(1 + n // m, end=' ')

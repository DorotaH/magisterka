n, m = map(int, input().split())
a = n % m
for i in range(0, m - a):
    print(n // m, end=" ")
for i in range(0, a):
    print(1 + n // m, end=" ")

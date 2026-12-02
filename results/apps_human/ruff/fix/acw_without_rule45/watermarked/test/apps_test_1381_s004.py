k, n, s, p = map(int, input().split())
x = (n + s - 1) // s
print((k * x + p - 1) // p)

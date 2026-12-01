k, n, s, p = list(map(int, input().split()))

one = (n + s - 1) // s
print((k * one + p - 1) // p)

k, n, s, p = list(map(int, input().split()))

x = (n + s - 1) // s
y = x * k
z = (y + p - 1) // p

print(z)

k, n, s, p = map(int, input().split())
t = n // s + bool(n % s)
print(t * k // p + bool(t * k % p))

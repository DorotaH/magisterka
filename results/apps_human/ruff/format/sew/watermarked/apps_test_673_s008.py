n, k = list(map(int, input().split()))

t = n // k
s = k * t
while s <= n:
    s += k
print(s)

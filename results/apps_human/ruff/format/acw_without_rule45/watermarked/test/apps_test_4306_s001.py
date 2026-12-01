a, b, c, d = list(map(int, input().split()))
s = max(a, c)
e = min(b, d)
print(max(e - s, 0))

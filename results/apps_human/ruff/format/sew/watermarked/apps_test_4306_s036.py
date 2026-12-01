a, b, c, d = map(int, input().split())
s, e = max(a, c), min(b, d)
print(e - s if e - s > 0 else 0)

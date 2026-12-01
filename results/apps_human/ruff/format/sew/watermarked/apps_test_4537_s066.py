a, b = map(int, input().split())
s, t = a + b, a - b
w = b * a

print(max(s, t, w))

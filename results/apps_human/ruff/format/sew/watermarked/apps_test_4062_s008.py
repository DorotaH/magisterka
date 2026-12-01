a, b, c, d = map(int, input().split())

x1, x2 = a * c, a * d
x3, x4 = b * c, b * d

ans = max(x1, x2, x3, x4)
print(ans)

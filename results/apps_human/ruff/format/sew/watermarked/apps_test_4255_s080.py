a, b, c = map(int, input().split())

ma = max(a, b, c)
if a == ma:
    ans = b * c
elif ma == b:
    ans = c * a
else:
    ans = b * a

print(ans // 2)

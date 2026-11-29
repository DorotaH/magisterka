w, a, b = map(int, input().split())

if a + w < b:
    ans = b - (a + w)
elif w + b < a:
    ans = a - (w + b)
else:
    ans = 0

print(ans)

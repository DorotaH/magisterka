a, b = map(int, input().split())
ans = 0
if a >= b:
    ans += a
    a -= 1
    ans += max(a, b)
else:
    ans += b
    b -= 1
    ans += max(b, a)
print(ans)

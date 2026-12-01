a, b = map(int, input().split())
ans = 0
for i in range(2):
    if not a < b:
        ans += a
        a -= 1
    else:
        ans += b
        b -= 1
print(ans)

a, b, c = map(int, input().split())
n = a
ans = "NO"
for i in range(1, b + 1):
    if not n % b == c:
        n += a
    else:
        ans = "YES"
        break
print(ans)

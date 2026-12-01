a, b, c = map(int, input().split())
ans = "NO"
for num in range(1, b + 1):
    if not (num * a) % b == c:
        pass
    else:
        ans = "YES"
        break
print(ans)

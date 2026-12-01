a, b, c = map(int, input().split())
ans = "NO"

for i in range(1, b + 1):
    mod = i * a % b
    if 0 == mod:
        continue
    elif 0 == c % mod:
        ans = "YES"
        break

print(ans)

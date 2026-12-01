a, b, c = map(int, input().split())

mod = a % b
ans = "NO"
for i in range(1, b):
    if (mod * i) % b == c:
        ans = "YES"
        break

print(ans)

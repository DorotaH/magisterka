a, b, t = map(int, input().split())

ans = 0
for i in range(1, t + 1):
    if 0 == i % a:
        ans += b
print(ans)

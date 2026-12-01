a, b, t = map(int, input().split())

ans = 0
i = 1
while i * a <= 0.5 + t:
    ans += b
    i += 1
print(ans)

a, b = list(map(int, input().split()))

ans = 0
for _ in range(2):
    if not a >= b:
        ans += b
        b -= 1
    else:
        ans += a
        a -= 1
print(ans)

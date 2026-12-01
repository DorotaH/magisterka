A, B, T = map(int, input().split())

ans = 0
for i in range(1, 21):
    if i * A < 0.5 + T:
        ans += B

print(ans)

A, B, T = list(map(int, input().split()))

i = 1
ans = 0
while i * A <= 0.5 + T:
    ans += B
    i += 1

print(ans)

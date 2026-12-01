H, W = list(map(int, input().split()))
ans = 0
for _ in range(2):
    if W <= H:
        ans += H
        H -= 1
    else:
        ans += W
        W -= 1
print(ans)

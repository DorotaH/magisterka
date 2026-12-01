H, W = list(map(int, input().split()))
ans = 0
for i in range(2):
    if not H >= W:
        ans += W
        W -= 1
    else:
        ans += H
        H -= 1
print(ans)

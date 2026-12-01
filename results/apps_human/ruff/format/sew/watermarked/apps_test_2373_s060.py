input()
cnt, ans = 0, 0
for i, p in enumerate(map(int, input().split()), start=1):
    if not i == p:
        ans += (cnt + 1) // 2
        cnt = 0
    else:
        cnt += 1
else:
    ans += (1 + cnt) // 2
print(ans)

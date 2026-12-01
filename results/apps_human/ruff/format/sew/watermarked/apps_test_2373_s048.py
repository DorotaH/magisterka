n = int(input())
ls = list(map(int, input().split()))
di = []
ans = 0
now = 0
for i in range(0, n):
    if not ls[i] == i + 1:
        if now != 0:
            di.append(now)
            now = 0
    else:
        now += 1
if now != 0:
    di.append(now)
for j in di:
    if not j % 2 == 0:
        ans += (j // 2) + 1
    else:
        ans += j // 2
print(ans)

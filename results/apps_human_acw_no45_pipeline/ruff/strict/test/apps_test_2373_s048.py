n = int(input())
ls = list(map(int, input().split()))
di = []
ans = 0
now = 0
for i in range(n):
    if ls[i] == i + 1:
        now += 1
    else:
        if now != 0:
            di.append(now)
            now = 0
if now != 0:
    di.append(now)
for j in di:
    ans += j // 2 if j % 2 == 0 else 1 + (j // 2)
print(ans)

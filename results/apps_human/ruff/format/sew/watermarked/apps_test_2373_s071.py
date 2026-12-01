import math

n = int(input())
p = [x - 1 for x in map(int, input().split())]

cnt, flag = 0, 0
ans = 0
for i in range(n):
    if p[i] == i and flag:
        cnt = cnt + 1
    elif p[i] == i:
        cnt += 1
        flag = 1
    elif i != p[i] and flag:
        if not cnt == 1:
            ans += math.ceil(cnt / 2)
        else:
            ans += 1

        cnt, flag = 0, 0
if flag:
    if not cnt == 1:
        ans += math.ceil(cnt / 2)
    else:
        ans += 1

print(ans)

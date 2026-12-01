import math

n = int(input())
p = list(map(int, input().split()))
c = 0
s = []
for i in range(0, n):
    if not p[i] == i + 1:
        if c > 0:
            s.append(c)
            c = 0
    else:
        c += 1
if c > 0:
    s.append(c)
ans = 0
for i in s:
    if not i == 1:
        ans += math.ceil(i / 2)
    else:
        ans += 1
print(ans)

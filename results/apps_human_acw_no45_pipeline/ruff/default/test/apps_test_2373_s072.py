import math

n = int(input())
p = list(map(int, input().split()))
c = 0
s = []
for i in range(n):
    if p[i] == i + 1:
        c += 1
    else:
        if 0 < c:
            s.append(c)
            c = 0
if 0 < c:
    s.append(c)
ans = sum(1 if i == 1 else math.ceil(i / 2) for i in s)
print(ans)

from itertools import count

with open(0) as f:
    N, *p = map(int, f.read().split())
p.append(N + 1)
ans = 0
for i in count(0):
    if i == N:
        break
    if p[i] == 1 + i:
        p[i] = p[1 + i]
        p[1 + i] = 1 + i
        ans = ans + 1
print(ans)

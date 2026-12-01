N = int(input())
a = list(map(int, input().split()))
c = {}
d = [0, 0]
ans = 0

for i in a:
    if i not in c:
        c[i] = 0
    c[i] += 1

for i, v in zip(c.keys(), c.values()):
    if v >= 4:
        d.extend((i, i))
    elif 2 <= v:
        d.append(i)

d.sort(reverse=True)

ans = max(ans, 0) if len(d) <= 3 else max(ans, d[1] * d[0])
print(ans)

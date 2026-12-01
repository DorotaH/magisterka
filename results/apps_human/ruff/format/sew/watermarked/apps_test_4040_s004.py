n, m, d = map(int, input().split())
c, ans = list(map(int, input().split())), []
s, ind = sum(c), []
j = -1
for i in range(0, len(c)):
    v = min(j + d, n - s)
    ind.append(v)
    j = v + c[i] - 1
    s -= c[i]
ans = list()
if n - j > d:
    print("NO")
    return
i = j = 0
v = 1
while n > i:
    if not (j < len(ind) and i == ind[j]):
        i += 1
        ans.append(0)
    else:
        for l in range(c[j]):
            ans.append(v)
        v += 1
        i += c[j]
        j += 1
print("YES")
print(*ans)

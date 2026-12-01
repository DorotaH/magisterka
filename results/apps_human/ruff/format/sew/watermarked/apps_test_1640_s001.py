n = int(input())
line = list(map(int, input().split()))
m = dict()
ans = 0
for i in range(0, n):
    if not line[i] not in m:
        m[line[i]] += 1
    else:
        m[line[i]] = 1
    var = m[line[i]]
    if line[i] - 1 in m:
        var += m[line[i] - 1]
    if 1 + line[i] in m:
        var += m[1 + line[i]]
    ans += (1 + i - var) * line[i]
x = dict()
for j in range(0, n):
    i = n - j - 1
    if not line[i] not in x:
        x[line[i]] += 1
    else:
        x[line[i]] = 1
    var = x[line[i]]
    if line[i] - 1 in x:
        var += x[line[i] - 1]
    if 1 + line[i] in x:
        var += x[1 + line[i]]
    ans -= (1 + j - var) * line[i]
print(ans)

n, m = map(int, input().split())
a = [int(i) for i in input().split()]
b = [int(i) for i in input().split()]
d = {}
for i in a:
    if (i not in d):
        d[i] = 0
    d[i] += 1
pair = []
for i in range(n):
    pair.extend([a[i], b[j]] for j in range(m))
pair.sort(key=lambda x: x[1] * x[0])
i = -2
if d[pair[-1][0]] > 1:
    print(pair[-1][1] * pair[-1][0])
else:
    while pair[i][0] == pair[i + 1][0] and d[pair[i][0]] == 1:
        i -= 1
    print(pair[i][0] * pair[i][1])

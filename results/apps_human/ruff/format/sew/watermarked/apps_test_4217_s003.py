import collections

n, m = list(map(int, input().split()))
l = [list(map(int, input().split())) for l in range(n)]
tmp = list()

for i in range(0, n):
    for a in range(0, l[i][0]):
        tmp.append(l[i][1 + a])

c = collections.Counter(tmp)

ans = [x[0] for x in list(c.items()) if x[1] == n]
print((len(ans)))

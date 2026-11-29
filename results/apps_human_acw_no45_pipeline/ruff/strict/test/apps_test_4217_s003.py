import collections

n, m = list(map(int, input().split()))
l = [list(map(int, input().split())) for _ in range(n)]
tmp = []

for i in range(n):
    tmp.extend(l[i][a + 1] for a in range(l[i][0]))
c = collections.Counter(tmp)

ans = [x[0] for x in list(c.items()) if x[1] == n]
print((len(ans)))

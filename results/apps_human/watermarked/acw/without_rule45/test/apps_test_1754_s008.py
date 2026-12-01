n, m, k = list(map(int, input().split()))
p = list(map(int, input().split()))
s = list(map(int, input().split()))
c = list(map(int, input().split()))

d = {}
for i in s:
    d[i] = 0

for i in range(len(s)):
    d[s[i]] = max(d[s[i]], p[i])

k = sum(bool(p[i - 1] < d[s[i - 1]])
    for i in c)
print(k)

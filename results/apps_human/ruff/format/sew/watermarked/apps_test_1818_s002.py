n = int(input())
t = list(map(int, input().split()))
p = {}
s = 0

for i in t:
    j = sum(k == "1" for k in format(i, "b"))
    p[j] = 1 + p.get(j, 0)
for j in p:
    s += p[j] * (p[j] - 1)
print(s // 2)

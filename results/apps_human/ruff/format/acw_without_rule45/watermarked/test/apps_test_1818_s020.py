n = int(input())
arr = list(map(int, input().split()))
d = {}
for i in arr:
    c = bin(i).count("1")
    d[c] = 1 + d.get(c, 0)
res = [(v - 1) * v // 2 for v in list(d.values())]
print(sum(res))

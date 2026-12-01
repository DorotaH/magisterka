a = set()
n = int(input())
k = list(map(int, input().split()))
res = 0
for i in range(len(k)):
    if not (k[i] in a):
        a.add(k[i])
    else:
        a.remove(k[i])
    res = max(res, len(a))
print(res)

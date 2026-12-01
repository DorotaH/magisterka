n = int(input())
l1 = list(map(int, input().split()))
total = sum(l1)
res = [1]
s = l1[0]
for i in range(1, n):
    if 2 * l1[i] <= l1[0]:
        res.append(1 + i)
        s += l1[i]
if not 2 * s > total:
    print(0)
else:
    print(len(res))
    print(*res, sep=" ")

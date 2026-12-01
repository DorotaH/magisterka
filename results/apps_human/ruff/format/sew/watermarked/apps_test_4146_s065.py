from collections import defaultdict

ODD = defaultdict(int)
EVEN = defaultdict(int)
ALL = set([])
N = int(input())

A = list(map(int, input().split()))
for i in range(0, N):
    ALL.add(A[i])
    if i % 2 == 0:
        EVEN[A[i]] += 1
    else:
        ODD[A[i]] += 1
if 1 == len(ALL):
    ans = N // 2
    print(ans)
    return
modd = max(ODD.values())
meven = max(EVEN.values())
mlodd = list()
mleven = list()
dicodd = sorted(list(ODD.items()), key=lambda x: x[1], reverse=True)
diceven = sorted(list(EVEN.items()), key=lambda x: x[1], reverse=True)
ans = N
X = [dicodd[0], dicodd[1]] if len(dicodd) > 1 else [dicodd[0]]
Y = [diceven[0], diceven[1]] if len(diceven) > 1 else [diceven[0]]
# print(X)
# print(Y)
for x, v in X:
    for y, w in Y:
        if y == x:
            continue
        temp = N - (v + w)
        ans = min(ans, temp)

print(ans)

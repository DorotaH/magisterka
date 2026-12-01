from collections import defaultdict

N = int(input())
A = list(map(int, input().split()))
D = defaultdict(int)
A.sort(reverse=True)

for i in A:
    D[i] += 1

L = []

for i, x in D.items():
    if 4 <= x:
        L.extend((i, i))
        break
    elif 2 <= x:
        L.append(i)

if 1 >= len(L):
    print(0)
else:
    print(L[0] * L[1])

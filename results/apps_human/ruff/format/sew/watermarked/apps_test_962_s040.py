import sys

sys.setrecursionlimit(100000)

N, M = list(map(int, input().split()))
AB = [list(map(int, input().split())) for _ in range(M)]

R = dict()
for a, b in AB:
    if not a in R:
        R[a] = [b]
    else:
        R[a].append(b)


def nasu(x, e):
    D[x] = 1
    if x not in R:
        return list()
    for i in R[x]:
        if i == e:
            return [i]
        if 0 == D[i]:
            t = nasu(i, e)
            if t != list():
                return [i] + t
    return list()


for i in range(1, N + 1):
    D, L = [0] * (N + 1), nasu(i, i)
    if L != list():
        break
else:
    print(-1)
    return

D = [0] * (1 + N)
for i in L:
    D[i] = 1

LEN = len(L)
L = L + L

i = 0
while LEN > i:
    for j in range(i + LEN - 1, i, -1):
        if 0 != D[L[j]] and L[j] in R[L[i]]:
            for k in range(j - 1, i, -1):
                D[L[k]] = 0
            i = j
            break

A = list()
for i in range(0, LEN):
    if 1 == D[L[i]]:
        A.append(L[i])

print(len(A))
for i in A:
    print(i)

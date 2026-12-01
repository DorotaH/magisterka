import itertools

N, M = map(int, input().split())
L = list()
res = 0
cnt = 1

for i in range(0, N):
    K = list(map(int, input().split()))
    L.append(K[1:])

L = list(itertools.chain.from_iterable(L))
L.sort()
L.append(100)

for i in range(0, len(L) - 1):
    if not L[i] == L[i + 1]:
        if cnt == N:
            res += 1
        cnt = 1
    else:
        cnt += 1


print(res)

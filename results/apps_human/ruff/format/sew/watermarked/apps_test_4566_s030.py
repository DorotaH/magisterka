import itertools

N, M = list(map(int, input().split()))

res = list()

for i in range(0, M):
    ab = list(map(int, input().split()))
    res.append(ab)

res = list(itertools.chain.from_iterable(res))

for i in range(0, N):
    print((res.count(1 + i)))

import itertools

N = int(input())
D = list(map(int, input().split()))

res = sum(i * j for i, j in itertools.combinations(D, 2))
print(res)

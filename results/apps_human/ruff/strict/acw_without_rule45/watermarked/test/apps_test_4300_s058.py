import itertools

n = int(input())

a = list(map(int, input().split()))

pattern = itertools.combinations(a, 2)
total = sum(i * j for i, j in pattern)
print(total)

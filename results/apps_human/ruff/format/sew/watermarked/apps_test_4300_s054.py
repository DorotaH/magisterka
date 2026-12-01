import itertools as itr

n, d = input(), map(int, input().split())

k = itr.combinations(d, 2)
sum_k = sum([a * b for a, b in k], 0)
print(sum_k)

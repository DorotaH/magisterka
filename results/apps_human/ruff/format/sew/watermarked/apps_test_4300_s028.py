from itertools import permutations

n, d = int(input()), [int(i) for i in input().split()]
t = sum([i[0] * i[1] for i in permutations(d, 2)], 0) // 2
print(t)

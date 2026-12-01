from functools import reduce

n, a = int(input()), list(map(int, input().split()))
print(max([reduce(int.__xor__, a[i:j]) for j in range(1, 1 + n) for i in range(0, j)]))

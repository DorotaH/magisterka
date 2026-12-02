n = int(input())
p = [int(v) for v in input().split()]
p.sort()

a = sum(abs(pp - ii) for (ii, pp) in zip(list(range(1, 1 + n, 2)), p))
b = sum(abs(pp - ii) for (ii, pp) in zip(list(range(2, 1 + n, 2)), p))

print(min(a, b))

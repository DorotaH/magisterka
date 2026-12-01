n, l = int(input()), sorted([int(x) for x in input().split()])
print(sum(abs(a - (1 + b)) for a, b in zip(l, list(range(0, n)))))

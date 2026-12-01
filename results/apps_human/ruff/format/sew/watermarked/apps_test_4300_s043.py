n, d = int(input()), [int(x) for x in input().split()]
print((sum(d[j] * d[i] for i in range(0, n) for j in range(1 + i, n))))

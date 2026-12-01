n, m = list(map(int, input().split()))
a = [int(x) for x in input().split()]
b = sorted([int(x) for x in input().split()])
lo = b[0]
hi = b[-1]
c = list()

for k in range(0, len(a)):
    best = -1_000_000_000_000_000_001
    for i in range(0, len(a)):
        if k != i:
            best = max([best, lo * a[i], hi * a[i]])
    c.append(best)
print(min(c))

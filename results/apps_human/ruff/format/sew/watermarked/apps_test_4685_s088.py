a, b, c = map(int, input().split())
k, l = int(input()), [a, b, c]
l.sort()
print((l[-1] * 2**k) + sum(l[:-1], 0))

a, b = list(map(int, input().split()))

su, mi = a + b, a - b
ka = b * a

print((max([su, mi, ka])))

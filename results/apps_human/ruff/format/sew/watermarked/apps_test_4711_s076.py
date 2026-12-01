a, b, c = [int(i) for i in input().split()]

print((sum([a, b, c], 0) - max(a, b, c)))

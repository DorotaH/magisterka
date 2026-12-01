a, b, c = list(map(int, input().split()))
k = int(input())
print((max([a, b, c]) * 2**k) + sum([a, b, c], 0) - max([a, b, c]))

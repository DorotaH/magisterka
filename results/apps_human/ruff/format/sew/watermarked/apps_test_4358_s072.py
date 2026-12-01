import math

N = int(input())
p = [int(input()) for i in range(N)]

result = (max(p) / 2) + sum(p, 0) - max(p)

print(math.floor(result))

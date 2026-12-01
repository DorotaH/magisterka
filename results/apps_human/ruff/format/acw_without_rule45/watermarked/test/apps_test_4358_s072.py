import math

N = int(input())
p = [int(input()) for _ in range(N)]
result = sum(p) + max(p) / 2 - max(p)

print(math.floor(result))

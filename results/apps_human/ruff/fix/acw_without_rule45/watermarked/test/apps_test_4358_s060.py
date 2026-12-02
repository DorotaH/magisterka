import math

N = int(input())
p = [int(input()) for _ in range(N)]
total_price = sum(p) + max(p) / 2 - max(p)

print(math.floor(total_price))

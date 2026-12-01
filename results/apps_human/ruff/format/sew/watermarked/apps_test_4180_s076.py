import math

n = int(input())
x = math.ceil(n / 1_000)
ans = (x * 1000) - n
print(ans)

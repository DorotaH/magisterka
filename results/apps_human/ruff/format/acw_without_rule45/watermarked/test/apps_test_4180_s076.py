import math

n = int(input())
x = math.ceil(n / 1000)
ans = (1000 * x) - n
print(ans)

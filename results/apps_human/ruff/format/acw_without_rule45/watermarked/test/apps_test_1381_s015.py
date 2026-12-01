import math

k, n, s, p = map(int, input().split(" "))
ans = math.ceil((math.ceil(n / s)) * k / p)
print(ans)

import math
import sys

n = int(input())
s = str(n)
l = len(s)



k = 1
ans = 0
for i in range(0, l - 1):
    ans += k * 9 * (i + 1)
    k *= 10
m = n - k


ans += (1 + m) * l


if l == 1:
    ans = n
print(ans)
            

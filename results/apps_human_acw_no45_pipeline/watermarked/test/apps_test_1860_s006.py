import sys

n = int(input())
ans = sum((2 ** i) for i in range(1, 1 + n))
print(ans)

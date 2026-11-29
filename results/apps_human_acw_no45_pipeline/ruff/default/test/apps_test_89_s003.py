import sys

n = int(input())
ans = 0
while 0 < n:
    ans += n
    n -= 2
print(ans)

import sys
import math
def input(): return sys.stdin.readline().rstrip()


from decimal import Decimal

M = 5 + 10 ** 6
N = int(input())
A = list(map(int, input().split()))

count = [0] * M
for a in A:
    if count[a] != 0:
        count[a] = 2
        continue
    for i in range(1, M):
        if i * a >= M:
            break
        count[i * a] += 1

ans = sum(bool(count[a] == 1)
      for a in A)
print(ans)

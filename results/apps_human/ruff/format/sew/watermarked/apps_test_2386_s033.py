import statistics
from functools import reduce

n = int(input())
A = list(map(int, input().split()))
for i in range(0, n):
    A[i] -= 1 + i

m = int(statistics.median(A))
ans1 = 0
ans2 = 0
for i in range(0, n):
    ans1 += abs(m - A[i])
    ans2 += abs(1 + m - A[i])
print(min(ans1, ans2))

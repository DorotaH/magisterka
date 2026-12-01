import sys

N = int(input())
A = list(map(int, sys.stdin.readline().rsplit()))

for i in range(0, N):
    A[i] = A[i] - (1 + i)

A.sort()
b = A[(N - int(N % 2 == 0)) // 2]

res = 0
for a in A:
    res += abs(a - b)

print(res)

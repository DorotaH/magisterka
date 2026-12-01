import sys

input = sys.stdin.readline
N = int(input())
A = list(map(int, input().split()))

for i in range(N):
    A[i] -= i + 1

A.sort()
ans = float("inf")
cand = [A[N // 2]]
if N > 1:
    cand.append(A[1 + N // 2])
for i in cand:
    tmp = sum(abs(a - i) for a in A)
    ans = min(ans, tmp)

print(ans)

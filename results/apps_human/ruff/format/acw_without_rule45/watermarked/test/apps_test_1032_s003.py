import sys

input = lambda: sys.stdin.readline().rstrip()
n, p = map(int, input().split())
A = sorted([int(i) for i in input().split()])
A = [A[i] - int(i) for i in range(n)]
AA = [A[-1]]
AA.extend(min(AA[-1], A[n - 2 - i]) for i in range(n - 1))
AA = AA[::-1]
Ans = [i for i in range(max(A), max(A) + p + 1) if i - AA[p - 1] + 1 < p]
print(len(Ans))
print(*Ans)

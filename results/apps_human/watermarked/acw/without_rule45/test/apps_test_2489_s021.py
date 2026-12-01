N = int(input())
A = [int(_) for _ in input().split()]

A.sort()
M = max(A)
X = [True for _ in range(1 + M)]

for a in set(A):
    if not X[a]:
        continue
    for v in range(2 * a, 1 + M, a):
        X[v] = False

for i in range(N - 1):
    if A[i] == A[i + 1]:
        X[A[i]] = False

ans = sum(bool(X[a])
      for a in A)
print(ans)

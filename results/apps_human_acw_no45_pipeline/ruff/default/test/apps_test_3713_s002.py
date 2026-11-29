n = int(input())
A = list(map(int, " ".join(input()).split()))
res = 1 + sum(bool(A[i] != A[i - 1]) for i in range(1, len(A)))
print(min(2 + res, n))

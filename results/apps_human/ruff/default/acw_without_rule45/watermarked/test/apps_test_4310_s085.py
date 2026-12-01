A = list(map(int, input().split()))
A = sorted(A)
ret = sum(abs(A[i] - A[i + 1]) for i in range(len(A) - 1))
print(ret)

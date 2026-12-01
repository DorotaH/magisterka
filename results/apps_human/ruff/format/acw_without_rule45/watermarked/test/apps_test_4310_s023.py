A = list(map(int, input().split()))
A.sort()

ans = sum(abs(A[i] - A[i + 1]) for i in range(2))
print(ans)

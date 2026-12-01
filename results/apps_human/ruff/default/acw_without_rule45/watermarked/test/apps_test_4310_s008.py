A = list(map(int, input().split()))
A.sort()
ans = sum(A[i + 1] - A[i] for i in range(2))
print(ans)

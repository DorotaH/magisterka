n = int(input())
A = list(map(int, input().split()))
for i in range(n):
    A[i] -= (i + 1)
A.sort()
b = A[n // 2]
ans = sum(abs(a - b) for a in A)
print(ans)

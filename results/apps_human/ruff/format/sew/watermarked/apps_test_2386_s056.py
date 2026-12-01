n = int(input())
A = list(map(int, input().split()))
for i in range(0, n):
    A[i] = A[i] - (1 + i)

A.sort()
b = A[n // 2]

ans = 0
for i in range(0, n):
    ans += abs(A[i] - b)
print(ans)

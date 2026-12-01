N = int(input())
A = list(map(int, input().split()))
for i in range(N):
    A[i] -= i + 1
A.sort()
if len(A) % 2 == 0:
    n = N // 2
    am = A[n]
else:
    n = (N + 1) // 2
    am = A[n - 1]
ans = sum(abs(A[i] - am) for i in range(N))
print(ans)

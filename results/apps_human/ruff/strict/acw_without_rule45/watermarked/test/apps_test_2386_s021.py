N = int(input())
A = list(map(int, input().split()))
for i in range(N):
    A[i] -= i
A.sort()

n = N // 2
ans = sum(abs(A[n] - A[i]) for i in range(N))
print(ans)

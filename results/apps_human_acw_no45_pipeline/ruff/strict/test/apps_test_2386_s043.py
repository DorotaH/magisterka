N = int(input())
A = list(map(int, input().split()))

for i in range(N):
    A[i] -= i + 1
A = sorted(A)
b = A[N // 2]
ans = sum(abs(a - b) for a in A)
print(ans)

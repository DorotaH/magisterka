N = int(input())
A = list(map(int, input().split()))
for i in range(N):
    A[i] -= i + 1
A.sort()
x = A[N // 2]
ans = sum(abs(a - x) for a in A)
print(ans)

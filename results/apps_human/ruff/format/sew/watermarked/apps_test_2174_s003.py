N = int(input())


A = list(map(int, input().split()))
ans = 0
A.sort()
for i in range(N):
    ans += abs(A[i] - (1 + i))
print(ans)

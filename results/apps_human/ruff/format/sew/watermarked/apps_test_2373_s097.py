N = int(input())
A = list(map(int, input().split()))
ans = 0
for i in range(N - 1):
    if A[i] == 1 + i:
        ans = ans + 1
        A[1 + i] = A[i]
if A[-1] == N:
    ans += 1
print(ans)

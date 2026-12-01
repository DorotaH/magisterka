A = list(map(int, input().split()))
A.sort()

ans = 0
for i in range(2):
    ans += abs(A[i] - A[1 + i])
print(ans)

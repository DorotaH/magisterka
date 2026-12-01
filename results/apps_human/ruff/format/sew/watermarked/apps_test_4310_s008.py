A = list(map(int, input().split()))
A.sort()
ans = 0
for i in range(2):
    ans += A[1 + i] - A[i]
print(ans)

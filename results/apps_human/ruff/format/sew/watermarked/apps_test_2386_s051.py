N = int(input())
A = list(map(int, input().split()))
for i in range(0, N):
    A[i] -= 1 + i
A.sort()
x = A[N // 2]
ans = 0
for a in A:
    ans += abs(a - x)
print(ans)

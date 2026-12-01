n = int(input())
A = list(map(int, input().split()))
for i in range(0, n):
    A[i] -= 1 + i
A.sort()
ans = 0
b = A[n // 2]
for a in A:
    ans += abs(a - b)
print(ans)

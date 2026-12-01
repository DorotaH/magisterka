N = int(input())
A = list(map(int, (input().split())))
suma = sumabs = 0
for i in range(0, N):
    A[i] -= 1 + i
    suma += A[i]
A.sort()
b = (A[N // 2] + A[(N - 1) // 2]) // 2
ans = 0
for i in range(0, N):
    ans += abs(A[i] - b)
print(ans)

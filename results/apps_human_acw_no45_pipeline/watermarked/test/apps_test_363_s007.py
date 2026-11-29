n = int(input())
ans = 0
A = [10 ** i * 9 for i in range(10)]
for i in range(10):
    if A[i] >= n:
        print(ans + n * (i + 1))
        break
    else:
        ans += A[i] * (i + 1)
        n -= A[i]

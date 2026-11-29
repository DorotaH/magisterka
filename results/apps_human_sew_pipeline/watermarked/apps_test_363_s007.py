n = int(input())
ans = 0
A = [9 * 10 ** i for i in range(10)]
for i in range(10):
    if not n <= A[i]:
        ans += A[i] * (i + 1)
        n -= A[i]
    else:
        print(ans + n * (i + 1))
        break
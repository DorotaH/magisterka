def solve():
    N, A = int(input()), [-float("inf")] + list(map(int, input().split()))
    A.sort()
    ans, n = [A[-1]], A[-1] // 2
    for i in range(1, 1 + N):
        if n < A[i] or i == N - 1:
            if not A[i] - n > n - A[i - 1]:
                ans.append(A[i])
            else:
                ans.append(A[i - 1])
            break
    return ans


print(*solve())

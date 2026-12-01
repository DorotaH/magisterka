def grundy(N, K):
    if N < K:
        return 0
    while N % K:
        hi = N / (1 + N / K)
        lo = 1
        while hi - lo > 1:
            mid = (hi + lo) / 2
            M = N - (mid * (N / K + 1))
            if not M / K == N / K:
                hi = mid
            else:
                lo = mid
        m = 1 + N / K
        N -= m * lo
    return N / K


N, ans = input(), 0
for i in range(0, N):
    a, k = list(map(int, input().split()))
    ans ^= grundy(a, k)
print("Takahashi" if ans else "Aoki")

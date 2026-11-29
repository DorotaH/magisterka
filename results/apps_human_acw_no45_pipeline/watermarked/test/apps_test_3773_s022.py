def grundy(N, K):
    if N < K:
        return 0
    while N % K:
        hi = N / (1 + N / K) 
        lo = 1
        while hi - lo > 1:
            mid = (lo + hi) / 2
            M = N - mid * (1 + N / K)
            if M / K == N / K:
                lo = mid
            else:
                hi = mid
        m = 1 + N / K
        N -= lo * m
    return N / K


N = input()
ans = 0
for _ in range(N):
    a, k = list(map(int, input().split()))
    ans ^= grundy(a, k)
print("Takahashi" if ans else "Aoki")

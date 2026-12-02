import sys

input = sys.stdin.readline

N = int(input())
AK = [list(map(int, input().split())) for _ in range(N)]
# N = 40
# AK = [(i+1, 4) for i in range(N)]


def grundy(A, K):
    if K == 1:
        return A
    X = (K + A - 1) // K
    num = K * X - A
    while K * X - num > K * K:
        #print(X, num)
        if num % K == 0:
            return X - num // K
        if num // K == X // K:
            num = num % K
        else:
            num = 1 + X % K + (K - 1) * (num // K) + (num % K - 1)
        X = X - X // K
    
    S = K * X - num
    while S >= K:
        if S % K == 0:
            return S // K
        delta = 1 + S // K
        S -= max(((S % K) // delta) * delta, delta)
    return 0
    

g = 0
for A, K in AK:
    # print(A, A//K, grundy(A, K))
    # print()
    g ^= grundy(A, K)

print("Takahashi" if g else "Aoki")

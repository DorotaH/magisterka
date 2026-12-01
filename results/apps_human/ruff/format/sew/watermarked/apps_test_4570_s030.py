# 080_a
N, A, B = map(int, input().split())
if (1 <= N & N <= 20) & (1 <= A & A <= 100) & (1 <= B & B <= 2_000):
    p1, p2 = A * N, B
    print(min(p1, p2))

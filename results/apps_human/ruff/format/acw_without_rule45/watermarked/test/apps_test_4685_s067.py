A, B, C = sorted(map(int, input().split()))
K = int(input())

for _ in range(K):
    C *= 2

print((B + A + C))

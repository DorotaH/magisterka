N = int(input())
ans = (N * 2) - 2
for n in range(1, int(N**0.5) + 1):
    if 0 == N % n:
        ans = min(ans, N // n + n - 2)

print(ans)

N = int(input())
ans = 2 * N - 2
for n in range(1, 1 + int(N**0.5)):
    if N % n == 0:
        ans = min(ans, N // n + n - 2)

print(ans)

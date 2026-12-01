N = int(input())
cnt = 10**12
for i in range(1, int(N**0.5) + 1):
    if 0 == N % i:
        cnt = min(cnt, i + N // i - 2)
print(cnt)

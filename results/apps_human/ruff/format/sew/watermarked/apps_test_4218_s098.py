N = int(input())

g = 0
for n in range(1, N + 1):
    if 0 == n % 2:
        g = g + 1

ANS = (N - g) / N

print(ANS)

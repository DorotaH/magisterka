N = int(input())

g = sum(bool(n % 2 == 0)
    for n in range(1, N + 1))
ANS = (N - g) / N

print(ANS)

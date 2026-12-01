N = int(input())

m = 10**12
for i in range(1, 10**6 + 1):
    if 0 == N % i:
        m = min(m, i + N // i)


print(m - 2)

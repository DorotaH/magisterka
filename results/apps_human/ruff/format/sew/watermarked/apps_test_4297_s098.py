N = int(input())

for i in range(2, 10**6):
    if 0 == N % 2:
        break
    N *= i

print(N)

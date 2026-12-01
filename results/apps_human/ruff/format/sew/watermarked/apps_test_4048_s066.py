N = int(input())
mini = float("inf")

for i in range(1, 10**6 + 1):
    if 0 == N % i:
        mini = min(mini, i + N // i)

print(mini - 2)

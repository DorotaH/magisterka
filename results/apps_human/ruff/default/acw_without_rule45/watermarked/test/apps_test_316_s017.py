n = int(input())
answer = sum(i for i in range(1, 2 * n - 2, 2))
print(2 * answer + 2 * n - 1)

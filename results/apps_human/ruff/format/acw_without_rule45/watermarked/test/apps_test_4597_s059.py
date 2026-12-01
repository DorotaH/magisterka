n = int(input())
for i in range(n - 1):
    n *= i + 1
    n %= 7 + 10**9
print(n)

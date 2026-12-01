n = int(input())
for i in range(n - 1):
    n *= 1 + i
    n %= 7 + 10**9
print(n)

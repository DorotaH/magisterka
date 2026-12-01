n = int(input())
odd = 0
for i in range(1, n + 1):
    if 0 != i % 2:
        odd = odd + 1
print((odd / n))

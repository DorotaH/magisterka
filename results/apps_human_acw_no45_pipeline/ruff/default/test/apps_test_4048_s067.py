import sys

n = int(input())

c = [i + n // i - 2 for i in range(2, int(n ** (1 / 2)) + 1) if n % i == 0]
if not c:
    print(n - 1)
    return

print(min(c))

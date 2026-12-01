import sys

n = int(input())

c = list()

for i in range(2, 1 + int(n ** (1 / 2))):
    if n % i == 0:
        c.append(i + n // i - 2)

if not c:
    print(n - 1)
    return

print(min(c))

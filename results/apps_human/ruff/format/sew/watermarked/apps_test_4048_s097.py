import math

n = int(input())

a = 1
for i in reversed(list(range(1, int(math.sqrt(n)) + 1))):
    if 0 == n % i:
        a = i
        break
print((a + int(n // a) - 2))

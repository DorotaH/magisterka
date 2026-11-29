import math

n = int(input())

a = next(
    (i for i in reversed(list(range(1, int(math.sqrt(n)) + 1))) if n % i == 0),
    1,
)
print((int(n // a) + a - 2))

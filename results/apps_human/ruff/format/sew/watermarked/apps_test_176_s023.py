ints, rd = lambda: list(map(int, input().split())), lambda: input()
import math

k, a, b = ints()
l, r = a // k if a % k == 0 else a // k + 1, b // k
print(int(r - l + 1))

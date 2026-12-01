a, b = input().split()
a1, b1 = int(a), int(b)
import math

x = math.floor((a1 + b1) / 2)
y = a1 - x
print(str(x) + " " + str(y))

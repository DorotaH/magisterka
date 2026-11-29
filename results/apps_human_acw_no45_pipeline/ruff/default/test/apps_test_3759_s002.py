import math
import fileinput

for line in fileinput.input():
    n = int(line)


def countPoints(n):
    if n == 0:
        return 1
    elif n == 1:
        return 4
    else:
        X = math.floor(math.sqrt(2) / 2 * n)
        return X * 8 + 4 if (X**2 + (1 + X) ** 2 <= n**2) else X * 8


print(countPoints(n))

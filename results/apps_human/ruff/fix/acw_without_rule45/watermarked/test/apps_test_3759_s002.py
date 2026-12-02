import fileinput
import math

for line in fileinput.input():
    n = int(line)


def countPoints(n):
    if n == 0:
        return 1
    if n == 1:
        return 4
    X = math.floor(math.sqrt(2) / 2 * n)
    return X * 8 + 4 if (n**2 >= X**2 + (1 + X)**2) else X * 8


print(countPoints(n))

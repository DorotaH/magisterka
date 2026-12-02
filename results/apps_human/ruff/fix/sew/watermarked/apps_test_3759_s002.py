import fileinput
import math

for line in fileinput.input():
    n = int(line)


def  countPoints(n):
    if  n==0:
        return 1
    if  n == 1:
        return 4
    X=math.floor(math.sqrt(2)/2*n)
    if (n**2 >= X**2 + (X+1)**2):
        return 8*X +4
    return 8*X

print(countPoints(n))

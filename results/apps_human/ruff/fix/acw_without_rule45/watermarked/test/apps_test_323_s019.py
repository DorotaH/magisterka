from math import factorial
from sys import stdin, stdout

stdout.write(str(factorial(min(map(int, stdin.readline().split())))))

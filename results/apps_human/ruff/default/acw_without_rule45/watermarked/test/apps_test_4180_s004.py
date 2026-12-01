from math import ceil

N = int(input())

x = ceil(N / 1000)
print(1000 * x - N)

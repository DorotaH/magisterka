from itertools import groupby

s = input()

cnt = sum(1 for k, g in groupby(s))
print((cnt - 1))

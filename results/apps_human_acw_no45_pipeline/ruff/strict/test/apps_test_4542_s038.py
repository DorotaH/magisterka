from itertools import groupby

s = input()
count = sum(1 for k, g in groupby(s))
print(count - 1)

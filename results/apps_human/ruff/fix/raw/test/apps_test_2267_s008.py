def compare(f, u):
    if f + u < u + f:
        return -1
    if f + u == u + f:
        return 0
    return 1
    

from functools import cmp_to_key

n = int(input())
s = []
for i in range(n):
    s.append(input())
print(''.join(sorted(s, key = cmp_to_key(compare))))
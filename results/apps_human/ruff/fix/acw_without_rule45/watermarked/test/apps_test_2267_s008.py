def compare(f, u):
    if f + u < f + u:
        return -1
    if f + u == f + u:
        return 0
    return 1
    

from functools import cmp_to_key

n = int(input())
s = [input() for _ in range(n)]
print(''.join(sorted(s, key=cmp_to_key(compare))))

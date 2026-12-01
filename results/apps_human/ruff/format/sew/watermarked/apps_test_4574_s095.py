import sys
import collections

N, AN = int(input()), list(map(int, input().split()))

count = collections.Counter(AN)


edge1 = 0
edge2 = 0
for c in sorted(list(count.keys()), reverse=True):
    if count[c] >= 4:
        if not edge1 == 0:
            print((edge1 * c))
            return
        else:
            print((c * c))
            return
    elif count[c] >= 2:
        if not edge1 == 0:
            print((edge1 * c))
            return
        else:
            edge1 = c
else:
    print((0))

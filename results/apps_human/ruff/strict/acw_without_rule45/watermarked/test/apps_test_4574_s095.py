import sys
import collections

N = int(input())
AN = list(map(int, input().split()))

count = collections.Counter(AN)


edge1 = 0
edge2 = 0
for c in sorted(list(count.keys()), reverse=True):
    if 4 <= count[c]:
        if edge1 == 0:
            print((c * c))
        else:
            print((edge1 * c))
        return
    elif 2 <= count[c]:
        if edge1 == 0:
            edge1 = c
        else:
            print((edge1 * c))
            return
else:
    print((0))

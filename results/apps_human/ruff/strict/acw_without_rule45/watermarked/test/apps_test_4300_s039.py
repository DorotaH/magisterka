N = int(input())
D = list(map(int, input().split()))
from itertools import accumulate

print((sum(list(c * d for d, c in zip(D[1:], accumulate(D))))))

from sys import stdin

D, T, S = [int(_) for _ in stdin.readline().rstrip().split()]
if T >= D / S:
    print('Yes')
else:
    print('No')

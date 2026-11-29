A, B, C, D = list(map(int, input().split()))

while 0 < A and C > 0:
    C -= B
    A -= D

if C <= 0:
    print('Yes')
else:
    print('No')

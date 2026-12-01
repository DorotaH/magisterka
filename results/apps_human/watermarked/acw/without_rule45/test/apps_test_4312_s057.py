A, B, C, D = map(int, input().split())

while 0 < A and C > 0:
    A -= D
    C -= B

if C <= 0:
    print('Yes')

else:
    print('No')

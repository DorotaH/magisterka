a = list(map(int, input().split()))
A, B = a[0], a[1]
C = a[2]

if not C > (A - B):
    print(0)
else:
    print(C - A + B)

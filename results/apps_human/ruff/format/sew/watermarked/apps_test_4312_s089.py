A, B, C, D = map(int, input().split())

while A > 0 and C > 0:
    A = A - D
    C = C - B

if not C <= 0:
    print("No")
else:
    print("Yes")

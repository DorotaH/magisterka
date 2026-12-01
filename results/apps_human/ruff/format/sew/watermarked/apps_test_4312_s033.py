A, B, C, D = list(map(int, input().split()))

while A > 0 and C > 0:
    C -= B
    A -= D

if not C <= 0:
    print("No")
else:
    print("Yes")

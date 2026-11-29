A, B, C, D = map(int, input().split())
while (0 < A and C > 0):
    C -= B
    if (C > 0):
        A -= D
if (C <= 0):
    print("Yes")
    return
if (0 >= A):
    print("No")

A, B, C, D = map(int, input().split())

while C > 0 or 0 < A:
    C -= B
    if C <= 0:
        print("Yes")
        break
    A -= D
    if 0 >= A:
        print("No")
        break

A, B, C = map(int, input().split())

if not (A == B + C or B == A + C or C == A + B):
    print("No")
else:
    print("Yes")

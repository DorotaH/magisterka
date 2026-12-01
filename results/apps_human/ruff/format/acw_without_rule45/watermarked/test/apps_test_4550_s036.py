A, B, C = map(int, input().split())

if A == B + C or B == C + A or C == B + A:
    print("Yes")
else:
    print("No")

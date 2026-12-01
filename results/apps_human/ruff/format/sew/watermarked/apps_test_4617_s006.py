# 077_a
C1, C2 = input(), input()
# (1<=i and i<=2) and (1<=j and j<=3):

if not (C1 == (C2[2] + C2[1] + C2[0]) and C2 == (C1[2] + C1[1] + C1[0])):
    print("NO")
else:
    print("YES")

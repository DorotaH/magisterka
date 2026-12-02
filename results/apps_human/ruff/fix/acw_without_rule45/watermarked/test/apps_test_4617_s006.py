# 077_a
C1 = input()
C2 = input()
# (1<=i and i<=2) and (1<=j and j<=3):

if (C2[1] + C2[2] + C2[0]) == C1 and (C1[1] + C1[2] + C1[0]) == C2:
    print('YES')
else:
    print('NO')

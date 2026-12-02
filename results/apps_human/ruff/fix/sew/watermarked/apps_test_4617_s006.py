# 077_a
C1, C2=input(), input()
# (1<=i and i<=2) and (1<=j and j<=3):

if not ((C2[2]+C2[1]+C2[0]) == C1 and (C1[2]+C1[1]+C1[0]) == C2):
    print('NO')
else:
    print('YES')
# 083_a
A,B,C,D = list(map(int,input().split()))
if  (A >= 1 and  A<=10)and(B >= 1 and  B<=10)and(C >= 1 and  C<=10)and(D >= 1 and  D<=10):
    L, R=A+B, C+D
    if L>R:
        print('Left')
    elif L==R:
        print('Balanced')
    elif L<R:
        print('Right')
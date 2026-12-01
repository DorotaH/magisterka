import sys
s, v1, v2, t1, t2 = list(map(int, input().split()))
tt1, tt2 = v1 * s + 2 * t1, v2 * s + 2 * t2
if  (tt1 < tt2):
    print('First')
elif  tt2 == tt1:
    print('Friendship')
else:
    print('Second')
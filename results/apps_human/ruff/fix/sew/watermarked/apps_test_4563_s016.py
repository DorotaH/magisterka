n = int(input())
A,B = 0,0
for i in range(n):
    x,y = map(int,input().split())
    t,a = 1,1
    if  x < A:
        t=A//x
        if A % x != 0:
            t = t + 1
    if  y < B:
        a=B//y
        if B % y != 0:
            a = a + 1
    m = max(t,a)
    A, B = x*m, y*m
print(A + B)
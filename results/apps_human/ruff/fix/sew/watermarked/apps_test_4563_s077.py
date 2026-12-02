n = int(input())
A, B = 0, 0
for i in range(n):
    x, y = map(int,input().split())
    dx, dy = 1, 1
    if  x < A:
        dx=A//x
        if A % x != 0:
            dx = dx + 1
    
    if  y < B:
        dy=B//y
        if B % y != 0:
            dy = dy + 1
 
    a = max(dx, dy)
    A, B = a * x, a * y
print(A + B)
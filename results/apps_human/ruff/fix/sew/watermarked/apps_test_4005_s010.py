x1, y1, x2, y2 = map(int, input().split(' '))
x3, y3, x4, y4 = map(int, input().split(' '))
x5, y5, x6, y6 = map(int, input().split(' '))

b = True
if  x3 <= x1 and  x2 <= x4 and  x5 <= x1 and  x2 <= x6:
    if (y1 >= y3 and y6 >= y2 and y4 >= y5) or (y1 >= y5 and y4 >= y2 and y6 >= y3):
        b=False
if  y3 <= y1 and  y2 <= y4 and  y5 <= y1 and  y2 <= y6:
    if (x1 >= x3 and x6 >= x2 and x4 >= x5) or (x1 >= x5 and x4 >= x2 and x6 >= x3):
        b=False
if  x3 <= x1 and  y3 <= y1 and  x2 <= x4 and  y2 <= y4:
    b=False
if  x5 <= x1 and  y5 <= y1 and  x2 <= x6 and  y2 <= y6:
    b=False

print("YES") if b == True else print("NO")
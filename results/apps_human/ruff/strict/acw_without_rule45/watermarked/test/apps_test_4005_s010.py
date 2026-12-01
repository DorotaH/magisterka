x1, y1, x2, y2 = map(int, input().split(" "))
x3, y3, x4, y4 = map(int, input().split(" "))
x5, y5, x6, y6 = map(int, input().split(" "))

b = True
if (
    x1 >= x3
    and x2 <= x4
    and x1 >= x5
    and x2 <= x6
    and (y3 <= y1 and y6 >= y2 and y4 >= y5 or y5 <= y1 and y4 >= y2 and y6 >= y3)
):
    b = False
if (
    y3 <= y1
    and y4 >= y2
    and y5 <= y1
    and y6 >= y2
    and (x1 >= x3 and x2 <= x6 and x4 >= x5 or x1 >= x5 and x2 <= x4 and x3 <= x6)
):
    b = False
if x1 >= x3 and y3 <= y1 and x2 <= x4 and y4 >= y2:
    b = False
if x1 >= x5 and y5 <= y1 and x2 <= x6 and y6 >= y2:
    b = False

print("YES") if b == True else print("NO")

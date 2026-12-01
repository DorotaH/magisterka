x1, y1, x2, y2 = map(int, input().split())
x3, y3, x4, y4 = map(int, input().split())
x5, y5, x6, y6 = map(int, input().split())
if (y4 < y1 or y1 < y3 or x4 < x1 or x1 < x3) and (
    y1 < y5 or y6 < y1 or x1 < x5 or x6 < x1
):
    print("YES")
elif (y2 > y4 or y3 > y2 or x2 > x4 or x3 > x2) and (
    y5 > y2 or y2 > y6 or x5 > x2 or x2 > x6
):
    print("YES")
elif (y2 > y4 or y3 > y2 or x1 > x4 or x3 > x1) and (
    y5 > y2 or y2 > y6 or x5 > x1 or x1 > x6
):
    print("YES")
elif (y1 > y4 or y3 > y1 or x2 > x4 or x3 > x2) and (
    y5 > y1 or y1 > y6 or x5 > x2 or x2 > x6
):
    print("YES")
elif x5 > x4 and x1 < x5 < x2:
    print("YES")
elif x3 > x6 and x1 < x6 < x2:
    print("YES")
elif y3 > y6 and y1 < y6 < y2:
    print("YES")
elif y5 > y4 and y1 < y5 < y2:
    print("YES")
else:
    print("NO")

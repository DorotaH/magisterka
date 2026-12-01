x1, y1, x2, y2 = map(int, input().split())
x3, y3, x4, y4 = map(int, input().split())
x5, y5, x6, y6 = map(int, input().split())
if (y4 < y1 or y3 > y1 or x1 > x4 or x1 < x3) and (
    y5 > y1 or y6 < y1 or x1 < x5 or x1 > x6
):
    print("YES")
elif (y4 < y2 or y2 < y3 or x2 > x4 or x2 < x3) and (
    y5 > y2 or y6 < y2 or x2 < x5 or x2 > x6
):
    print("YES")
elif (y4 < y2 or y2 < y3 or x1 > x4 or x1 < x3) and (
    y5 > y2 or y6 < y2 or x1 < x5 or x1 > x6
):
    print("YES")
elif (y4 < y1 or y3 > y1 or x2 > x4 or x2 < x3) and (
    y5 > y1 or y6 < y1 or x2 < x5 or x2 > x6
):
    print("YES")
elif x4 < x5 and x1 < x5 < x2:
    print("YES")
elif x3 > x6 and x1 < x6 < x2:
    print("YES")
elif y6 < y3 and y1 < y6 < y2:
    print("YES")
elif y4 < y5 and y1 < y5 < y2:
    print("YES")
else:
    print("NO")

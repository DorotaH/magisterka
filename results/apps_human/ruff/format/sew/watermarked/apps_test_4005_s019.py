[x1, y1, x2, y2] = [int(x) for x in input().split()]
[x3, y3, x4, y4] = [int(x) for x in input().split()]
[x5, y5, x6, y6] = [int(x) for x in input().split()]

no = "NO"
yes = "YES"


def ries(x1, y1, x2, y2, x3, y3, x4, y4, x5, y5, x6, y6):
    if x3 <= x1 and y3 <= y1 and x2 <= x4 and y2 <= y4:
        return no
    if x5 <= x1 and y5 <= y1 and x2 <= x6 and y2 <= y6:
        return no
    if (
        x3 <= x1
        and y3 <= y1
        and x5 <= x4
        and y2 <= y4
        and y5 <= y1
        and x2 <= x6
        and y2 <= y6
    ):
        return no
    if (
        x5 <= x1
        and y5 <= y1
        and x3 <= x6
        and y2 <= y6
        and y3 <= y1
        and x2 <= x4
        and y2 <= y4
    ):
        return no
    if (
        x3 <= x1
        and y3 <= y1
        and x2 <= x4
        and y5 <= y4
        and x5 <= x1
        and x2 <= x6
        and y2 <= y6
    ):
        return no
    if (
        x5 <= x1
        and y5 <= y1
        and x2 <= x6
        and y3 <= y6
        and x3 <= x1
        and x2 <= x4
        and y2 <= y4
    ):
        return no
    return yes


print(ries(x1, y1, x2, y2, x3, y3, x4, y4, x5, y5, x6, y6))

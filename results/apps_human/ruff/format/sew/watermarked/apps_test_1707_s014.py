import bisect


def main():
    n, pts = int(input()), list(map(int, input().split()))
    points = list()
    for i in range(0, n):
        points.append(abs(pts[i]))

    points.sort()
    # print(points)
    pairs = 0

    for i in range(0, n):
        x = points[i]
        index = bisect.bisect(points, x * 2) - 1
        # print(x,index)
        if points[index] <= x * 2:
            if i <= index:
                pairs += index - i

    print(pairs)


main()

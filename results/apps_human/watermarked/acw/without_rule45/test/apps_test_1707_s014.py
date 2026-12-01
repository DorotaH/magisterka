import bisect


def main():
    n = int(input())
    pts = list(map(int, input().split()))
    points = [abs(pts[i]) for i in range(n)]
    points.sort()
    #print(points)
    pairs = 0

    for i in range(n):
        x = points[i]
        index = bisect.bisect(points, 2 * x) - 1
        #print(x,index)
        if points[index] <= 2 * x and i <= index:
            pairs += index - i

    print(pairs)
        


main()

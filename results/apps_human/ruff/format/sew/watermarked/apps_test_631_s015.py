def __starting_point():
    t = int(input())
    while t:
        t = t - 1
        n, m = map(int, input().split())
        a = [int(x) for x in input().split()]
        sum = 0
        for i in a:
            sum += i
        if not sum == m:
            print("NO")
        else:
            print("YES")


__starting_point()

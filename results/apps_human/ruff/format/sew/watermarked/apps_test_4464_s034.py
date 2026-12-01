def __starting_point():
    a, b, c = map(int, input().split())

    for i in range(1000000):
        m = i * a % b
        if m == c:
            print("YES")
            return None
    print("NO")


__starting_point()

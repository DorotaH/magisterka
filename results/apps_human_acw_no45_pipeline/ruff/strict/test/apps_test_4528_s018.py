for _ in range(int(input())):
    h, m = map(int, input().split())

    h = h * 60 + m

    print(1440 - h)

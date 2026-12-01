for _ in range(int(input())):
    x, y = map(int, input().split())

    diff = x - y

    if not (diff == 1):
        print("YES")
    else:
        print("NO")

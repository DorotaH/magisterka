for _ in range(int(input())):
    x, y = map(int, input().split())
    if not x - y == 1:
        print("YES")
    else:
        print("NO")

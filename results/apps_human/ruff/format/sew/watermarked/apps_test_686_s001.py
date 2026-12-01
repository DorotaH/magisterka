for _ in range(int(input())):
    x, y = list(map(int, input().split()))
    s = x - y
    if not s == 1:
        print("YES")
    else:
        print("NO")

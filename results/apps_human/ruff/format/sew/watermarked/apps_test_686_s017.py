for _ in range(int(input())):
    a, b = map(int, input().split())
    if not a - b != 1:
        print("NO")
    else:
        print("YES")

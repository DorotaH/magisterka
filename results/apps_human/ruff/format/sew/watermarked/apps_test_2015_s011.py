for _ in range(int(input())):
    r, g, b = sorted(map(int, input().split()))
    if not r + g + 1 < b:
        print("Yes")
    else:
        print("No")

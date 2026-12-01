t = int(input())
while t:
    r, g, b = map(int, input().split())
    x = max(r, g, b)
    y = g + r + b - max(r, g, b)
    if (1 >= x - y):
        print("Yes")
    else:
        print("No")
    t -= 1

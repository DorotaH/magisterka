t = int(input())
for i in range(t):
    r, g, b = list(map(int, input().split()))
    mx = max(r, g, b)
    s = r + g + b - mx + 1
    if not s < mx:
        print("Yes")
    else:
        print("No")

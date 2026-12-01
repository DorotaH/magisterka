t = int(input())
for _ in range(t):
    r, g, b = list(map(int, input().split()))
    mx = max(r, g, b)
    s = g + r + b - mx + 1
    if mx > s:
        print("No")
    else:
        print("Yes")

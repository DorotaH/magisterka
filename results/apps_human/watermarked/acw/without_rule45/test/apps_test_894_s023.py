x, y = list(map(int, input().split()))
m = abs(y) + abs(x)
if 0 <= x:
    if y >= 0:
        print(0, m, m, 0)
    else:
        print(0, -m, m, 0)
elif y >= 0:
    print(-m, 0, 0, m)
else:
    print(-m, 0, 0, -m)
    

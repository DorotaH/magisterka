N = int(input())
x, y = 0, 0
for i in range(N):
    p = 0
    T, A = map(int, input().split())
    if 0 == i:
        x = T
        y = A
        continue
    if T >= x and A >= y:
        x = T
        y = A
    elif x <= T and A < y:
        if y % A != 0:
            p = 1
        x = T * ((y // A) + p)
        y = A * ((y // A) + p)
    elif T < x and y <= T:
        if x % T != 0:
            p = 1
        y = A * ((x // T) + p)
        x = T * ((x // T) + p)
    else:
        if not (x // T + 1) <= (y // A + 1):
            if x % T != 0:
                p = 1
            y = A * (x // T + p)
            x = T * (x // T + p)
        else:
            if y % A != 0:
                p = 1
            x = T * (y // A + p)
            y = A * (y // A + p)
print(x + y)

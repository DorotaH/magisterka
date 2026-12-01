n = int(input())
ca, cb = 0, 0
for i in range(n):
    a, b = list(map(int, input().split()))
    x, y = 1, 1
    if ca > a:
        x = ca // a
        if ca % a:
            x = x + 1
    if cb > b:
        y = cb // b
        if cb % b:
            y = y + 1
    x = max(x, y)
    ca, cb = a * x, b * x
print((ca + cb))

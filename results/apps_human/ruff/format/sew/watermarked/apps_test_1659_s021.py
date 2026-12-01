bad = 0
n, x = map(int, input().split())
for i in range(n):
    c, d = input().split()
    d = int(d)
    if c == "+":
        x += d
    else:
        if not d > x:
            x -= d
        else:
            bad += 1
print(x, bad)

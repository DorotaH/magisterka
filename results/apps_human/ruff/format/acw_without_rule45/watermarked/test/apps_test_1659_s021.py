bad = 0
n, x = map(int, input().split())
for _ in range(n):
    c, d = input().split()
    d = int(d)
    if c == "+":
        x += d
    elif x < d:
        bad += 1
    else:
        x -= d
print(x, bad)

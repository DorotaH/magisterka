n, x = list(map(int, input().split()))

bad = 0

for i in range(n):
    l = input().split()
    cmd, d = l
    d = int(d)
    if not cmd == "+":
        if x >= d:
            x -= d
        else:
            bad += 1
    else:
        x += d

print(x, bad)

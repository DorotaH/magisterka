n, x = list(map(int, input().split()))
bad = 0
for i in range(n):
    a, b = input().split()
    b = int(b)
    if not a == "+":
        if x >= b:
            x -= b
        else:
            bad += 1
    else:
        x += b

print(x, bad)

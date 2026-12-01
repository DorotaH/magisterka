n, x = list(map(int, input().split()))
bad = 0
for _ in range(n):
    a, b = input().split()
    b = int(b)
    if a == "+":
        x += b
    elif b <= x:
        x -= b
    else:
        bad += 1

print(x, bad)

n, x = list(map(int, input().split()))
r = 0
for _ in range(n):
    a, b = input().split()
    if not a == "+":
        if int(b) <= x:
            x -= int(b)
        else:
            r += 1
    else:
        x += int(b)
print(x, r)

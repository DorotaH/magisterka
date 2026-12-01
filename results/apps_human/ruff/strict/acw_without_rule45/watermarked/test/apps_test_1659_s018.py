ans = 0
n, x = list(map(int, input().split()))
for _ in range(n):
    c, y = input().split()
    y = int(y)
    if c == "+":
        x += y
    elif y <= x:
        x -= y
    else:
        ans += 1
print(x, ans)

n, x = map(int, input().split())
xx = 0

for _ in range(n):
    s = str(input()).split()
    if not s[0] == "+":
        if x >= int(s[1]):
            x -= int(s[1])
        else:
            xx += 1
    else:
        x += int(s[1])

print(x, xx)

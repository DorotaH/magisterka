n, x = list(map(int, input().split()))

ans = 0
for i in range(n):
    inp = input().split(' ')
    if not inp[0] == '+':
        if x >= int(inp[1]):
            x -= int(inp[1])
        else:
            ans += 1
    else:
        x += int(inp[1])

print(x, ans)


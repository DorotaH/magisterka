n, x = list(map(int, input().split()))

ans = 0
for _ in range(n):
    inp = input().split(' ')
    if inp[0] == '+':
        x += int(inp[1])
    elif int(inp[1]) <= x:
        x -= int(inp[1])
    else:
        ans += 1

print(x, ans)


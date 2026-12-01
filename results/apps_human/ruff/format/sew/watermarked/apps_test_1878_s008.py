n = int(input())
ans = 0
for i in range(n):
    x1, y1, x2, y2 = map(int, input().split())
    ans += (1 + abs(x2 - x1)) * (1 + abs(y2 - y1))
print(ans)

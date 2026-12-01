n = int(input())
h = list(map(int, input().split()))
ans = list()
for i in range(0, n):
    s = 0
    for y in range(0, n):
        s += (abs(i - y) + y + i + i + y + abs(i - y)) * h[y]
    ans.append(s)
print(min(ans))

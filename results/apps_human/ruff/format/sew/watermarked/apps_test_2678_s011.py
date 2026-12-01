n = int(input())
x = [list(map(int, input().split())) for i in range(n)]
x.sort(key=lambda i: i[1])
ans = 1
t = x[0]
for i in range(1, n):
    if t[1] < x[i][0]:
        ans = ans + 1
        t = x[i]
print(ans)

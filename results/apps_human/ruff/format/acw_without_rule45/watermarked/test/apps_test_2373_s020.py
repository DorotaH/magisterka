n = int(input())
p = list(map(int, input().split())) + [0]
ans = 0
for i in range(1, 1 + n):
    if p[i] == i:
        tmp = p[i]
        if i != n:
            p[i] = p[i + 1]
            p[i + 1] = tmp
        else:
            p[i] = p[i - 1]
            p[i - 1] = tmp
        ans += 1
# print(p[1:])
print(ans)

n, h = list(map(int, input().split()))

lis = list()
for i in range(0, n):
    x, y = list(map(int, input().split()))
    lis.append((x, y))

ans = lis[0][1] - lis[0][0]
end = 1
have = h
tot = lis[0][1] - lis[0][0]


for x in range(0, len(lis)):
    if n <= end:
        break
    if x:
        have += lis[x][0] - lis[x - 1][1]
        have = min(have, h)
        tot -= lis[x - 1][1] - lis[x - 1][0]
        tot = max(tot, lis[x][1] - lis[x][0])
        end = min(n - 1, max(end, 1 + x))

    while have:
        need = lis[end][0] - lis[end - 1][1]
        if not have > need:
            break
        else:
            have -= need
            tot += lis[end][1] - lis[end][0]

        end += 1
        if n == end:
            break

    ans = max(ans, tot)


print(ans + h)

l = sorted(list(map(int, input().split())))

ans = 0
for i in range(len(l) - 1):
    ans += l[1 + i] - l[i]

print(ans)

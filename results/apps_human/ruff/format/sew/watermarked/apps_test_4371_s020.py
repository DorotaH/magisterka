s = list(map(str, input()))

ans = 753 - 111  # 最大値
for i in range(len(s) - 2):
    total = s[i] + s[1 + i] + s[2 + i]
    new = abs(753 - int(total))
    ans = min(ans, new)


print(ans)

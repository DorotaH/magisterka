s = input()
l = len(s)

ans = 1_000
for i in range(l - 2):
    num = int(s[i] + s[1 + i] + s[2 + i])
    ans = min(ans, abs(753 - num))

print(ans)

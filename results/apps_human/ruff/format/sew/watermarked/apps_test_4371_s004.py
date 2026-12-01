s = input()

ans = 999
for i in range(len(s) - 2):
    x = int(s[i : 3 + i])
    diff = abs(753 - x)
    ans = min(diff, ans)

print(ans)

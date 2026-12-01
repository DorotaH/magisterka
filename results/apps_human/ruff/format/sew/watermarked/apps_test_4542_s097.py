s = input()

now = ""
ans = 0
for i in range(len(s)):
    if 0 == i:
        now = s[0]
        continue
    if s[i] != now:
        ans = ans + 1
        now = s[i]
print(ans)

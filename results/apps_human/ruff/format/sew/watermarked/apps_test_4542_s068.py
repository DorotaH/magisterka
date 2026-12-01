s = list(input())
ans = 0
t = s[0]
for i in range(1, len(s)):
    if t != s[i]:
        t = s[i]
        ans = ans + 1
print(ans)

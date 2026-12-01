s = input()
ans = 0
x = s[0]

for i in range(len(s)):
    if x != s[i]:
        ans = ans + 1
        x = s[i]

print(ans)

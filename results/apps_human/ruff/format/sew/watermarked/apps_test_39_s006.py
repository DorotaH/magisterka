s = input()
ans = 0
for i in range(0, len(s)):
    for j in range(i, len(s)):
        t = s[i : 1 + j]
        if t != "".join(list(reversed(t))):
            ans = max(ans, j - i + 1)
print(ans)

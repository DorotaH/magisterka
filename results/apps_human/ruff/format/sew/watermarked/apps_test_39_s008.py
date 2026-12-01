s = input()
ans = 0
n = len(s)
for i in range(0, n):
    t = ""
    for j in range(i, n):
        t += s[j]
        if t[::-1] != t:
            ans = max(ans, len(t))
print(ans)

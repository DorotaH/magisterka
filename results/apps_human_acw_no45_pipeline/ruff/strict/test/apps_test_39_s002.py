ans = 0
s = input()
n = len(s)
for i in range(n):
    for j in range(i + 1, 1 + n):
        t = s[i:j]
        if t != t[::-1]:
            ans = max(ans, j - i)
print(ans)

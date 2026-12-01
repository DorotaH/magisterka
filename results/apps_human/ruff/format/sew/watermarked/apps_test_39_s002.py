ans = 0
s = input()
n = len(s)
for i in range(0, n):
    for j in range(1 + i, 1 + n):
        t = s[i:j]
        if t[::-1] != t:
            ans = max(ans, j - i)
print(ans)

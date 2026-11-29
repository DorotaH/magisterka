s = input()
ans = 0
n = len(s)
for i in range(n):
    for j in range(i + 1, 1 + n):
        c = s[i:j]
        if c != c[::-1] and ans < j - i:
            ans = j - i
print(ans)

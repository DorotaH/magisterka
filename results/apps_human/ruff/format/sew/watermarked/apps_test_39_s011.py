s = input()
ans = 0
n = len(s)
for i in range(0, n):
    for j in range(1 + i, 1 + n):
        c = s[i:j]
        if c[::-1] != c and j - i > ans:
            ans = j - i
print(ans)

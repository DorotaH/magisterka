s = list(input())
tmp = 0
for i in range(1, len(s)):
    if s[i] != s[i - 1]:
        tmp = tmp + 1
print(tmp)

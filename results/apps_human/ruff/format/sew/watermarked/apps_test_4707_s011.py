s = list(map(int, input()))
count = 0
for i in range(len(s)):
    if 1 == s[i]:
        count = count + 1
print(count)

s = list(map(int, input()))
cnt = 0

for i in range(len(s) - 1):
    if s[i] == s[i + 1]:
        s[1 + i] = abs(s[i + 1] * 1 - 1)
        cnt = cnt + 1
print(cnt)

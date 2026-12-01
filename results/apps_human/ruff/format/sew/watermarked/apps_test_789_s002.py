n = input()
s = []
for i in range(len(n) - 1, -1, -1):
    if not int(n[i]) == 4:
        s.append(2)
    else:
        s.append(1)
cnt = 0
for i in range(0, len(s)):
    cnt += 2**i * s[i]
print(cnt)

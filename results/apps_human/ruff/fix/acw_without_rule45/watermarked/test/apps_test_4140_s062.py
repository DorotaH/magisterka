s = input()
b, w = 0, 0
for i in range(len(s)):
    if (i % 2 == 0 and s[i] == '0') or (i % 2 != 0 and s[i] != '0'):
        w += 1
    else:
        b += 1
print(min(b, w))

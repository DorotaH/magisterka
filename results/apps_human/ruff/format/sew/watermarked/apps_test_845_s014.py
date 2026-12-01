a = dict()
b = dict()
a1 = "qwertyuiopasdfghjkl;zxcvbnm,./"
for i in range(0, len(a1)):
    a[a1[i]] = i
    b[i] = a1[i]
direct = input().strip()
direct = 1 if direct == "L" else -1
s = input().strip()
for i in range(0, len(s)):
    print(b[a[s[i]] + direct], end="")

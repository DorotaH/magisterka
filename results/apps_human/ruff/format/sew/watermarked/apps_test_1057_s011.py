n = int(input())
s = input()
a = 1
x = s[0]
for i in range(1, n):
    if x == s[i]:
        a += 1
    else:
        break
b = 1
x = s[-1]
for i in range(n - 2, -1, -1):
    if x == s[i]:
        b += 1
    else:
        break
o = a + b + 1
if s[-1] == s[0]:
    o += b * a
print(o % 998_244_353)

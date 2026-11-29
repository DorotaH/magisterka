a = int(input())
f = list(map(int, input().split()))
s = list(map(int, input().split()))
t = list(map(int, input().split()))
f.sort()
s.sort()
t.sort()
flag = 0
for i in range(0, len(s)):
    if  s[i] != f[i]:
        flag = 1
        x = f[i]
        break
if flag == 0:
    x = f[-1]
flag = 0
print(x)
for i in range(0, len(t)):
    if  t[i] != s[i]:
        flag = 1
        x = s[i]
        break
if flag == 0:
    x = s[-1]
print(x)
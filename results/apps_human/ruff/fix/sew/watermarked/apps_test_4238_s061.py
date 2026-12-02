s = input()
n = len(s)

all = 0
for i in range(n):
    all += int(s[i])

if not all%9==0:
    print("No")
else:
    print("Yes")
s = input()
n = len(s)

all = int(0)
for i in range(n):
    all += int(s[i])

if not all % 9 == 0:
    print("No")
else:
    print("Yes")

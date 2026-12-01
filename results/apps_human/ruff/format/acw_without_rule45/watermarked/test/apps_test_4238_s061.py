s = input()
n = len(s)

all = int(0) + sum(int(s[i]) for i in range(n))
if all % 9 == 0:
    print("Yes")
else:
    print("No")

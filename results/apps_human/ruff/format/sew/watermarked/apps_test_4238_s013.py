n = input()
L = len(n)
s = 0

for i in range(L):
    s += int(n[i])

if not s % 9 == 0:
    print("No")
else:
    print("Yes")

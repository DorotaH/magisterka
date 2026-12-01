n = input()
s = 0

for i in range(len(n)):
    s += int(n[i])

if not s % 9 == 0:
    print("No")
else:
    print("Yes")

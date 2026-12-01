N = input()

s = 0

for i in range(len(N)):
    s += int(N[i])

if not s % 9 == 0:
    print("No")
else:
    print("Yes")

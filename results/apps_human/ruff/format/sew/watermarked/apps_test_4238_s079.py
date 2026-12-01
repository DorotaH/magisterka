n = input()
s = 0
for i in n:
    s += int(i)
if not s % 9 == 0:
    print("No")
else:
    print("Yes")

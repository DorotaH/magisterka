n = input()
num = 0
for i in n:
    num += int(i)
if not num % 9 == 0:
    print("No")
else:
    print("Yes")

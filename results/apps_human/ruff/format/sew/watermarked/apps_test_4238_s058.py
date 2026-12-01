line = input()
sum = 0
for x in line:
    sum = sum + int(x)
if not sum % 9 == 0:
    print("No")
else:
    print("Yes")

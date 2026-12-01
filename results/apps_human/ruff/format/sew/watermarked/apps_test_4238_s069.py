x = input()
x = list(x)
sum = 0
for i in x:
    sum += int(i)
if not sum % 9 == 0:
    print("No")
else:
    print("Yes")

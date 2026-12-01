x = input()

sum = 0
for i in x:
    sum = int(i) + sum

if sum % 9 == 0:
    print("Yes")
else:
    print("No")

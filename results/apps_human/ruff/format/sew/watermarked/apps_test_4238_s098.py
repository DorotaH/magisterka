s = input()
sum = 0
for i in s:
    sum += int(i)
if not (sum % 9 == 0):
    print("No")
else:
    print("Yes")

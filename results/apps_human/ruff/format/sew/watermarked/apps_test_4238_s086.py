n = input()
sum = 0
for i in range(len(n)):
    sum += int(n[i])
if not sum % 9 == 0:
    print("No")
else:
    print("Yes")

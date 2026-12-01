N = list(input())
sum = 0

for i in range(len(N)):
    sum += int(N[i])

if not sum % 9 == 0:
    print("No")
else:
    print("Yes")

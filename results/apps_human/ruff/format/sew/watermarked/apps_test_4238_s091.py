n = list(input())
num = 0
for i in range(len(n)):
    num += int(n[i])

if not num % 9 == 0:
    print("No")
else:
    print("Yes")

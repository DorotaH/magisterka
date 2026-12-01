n = list(input())
x = 0

for i in n:
    x += int(i)

if not x % 9 == 0:
    print("No")
else:
    print("Yes")

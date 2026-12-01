N = str(input())

tmp = 0
for n in N:
    tmp += int(n)

if not tmp % 9 == 0:
    print("No")
else:
    print("Yes")

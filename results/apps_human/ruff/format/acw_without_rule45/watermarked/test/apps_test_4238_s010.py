n = input()
num = sum(int(i) for i in n)
if num % 9 == 0:
    print("Yes")
else:
    print("No")

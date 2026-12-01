n = list(input())
x = sum(int(i) for i in n)
if x % 9 == 0:
    print("Yes")
else:
    print("No")

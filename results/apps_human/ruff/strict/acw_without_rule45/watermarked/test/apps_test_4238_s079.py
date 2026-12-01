n = input()
s = sum(int(i) for i in n)
if s % 9 == 0:
    print("Yes")
else:
    print("No")

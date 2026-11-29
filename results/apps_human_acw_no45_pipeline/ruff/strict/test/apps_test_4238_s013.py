n = input()
L = len(n)
s = sum(int(n[i]) for i in range(L))
if s % 9 == 0:
    print("Yes")
else:
    print("No")

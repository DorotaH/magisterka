n = input()
s = sum(int(n[i]) for i in range(len(n)))
if s % 9 == 0:
    print("Yes")
else:
    print("No")

n = input()
length = len(n)
ans = sum(int(n[i]) for i in range(length))
if ans % 9 == 0:
    print("Yes")
else:
    print("No")

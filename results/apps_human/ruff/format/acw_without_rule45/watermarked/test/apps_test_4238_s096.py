N = input()
n = len(N)
total = sum(int(N[i]) for i in range(n))
if total % 9 == 0:
    print("Yes")
else:
    print("No")

N = input()

s = sum(int(N[i]) for i in range(0, len(N)))
if s % 9 == 0:
    print("Yes")
else:
    print("No")

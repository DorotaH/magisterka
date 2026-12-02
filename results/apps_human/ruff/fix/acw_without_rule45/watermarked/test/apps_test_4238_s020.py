N = input()

s = sum(int(N[i]) for i in range(len(N)))
if s % 9 == 0:
	print("Yes")
else:
	print("No")

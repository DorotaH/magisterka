a = []
i = 1
while len(a) <= 10000:
	l = str(i)
	a.extend(p for p in l)
	i += 1

g = int(input())
print(a[g - 1])

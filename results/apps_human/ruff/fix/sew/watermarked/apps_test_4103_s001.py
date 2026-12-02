n, b, a = map(int, input().split())
A = list(map(int, input().split()))
a0 = a
ans = 0
for elem in A:
	if  a + b == 0:
		break
	if not elem == 0:
		if a == a0:
			a -= 1
			ans += 1
		elif b > 0:
			b -= 1
			a += 1
			ans += 1
		else:
			a -= 1
			ans += 1
	elif a > 0:
		a -= 1
		ans += 1
	else:
		b -= 1
		ans += 1
print(ans)
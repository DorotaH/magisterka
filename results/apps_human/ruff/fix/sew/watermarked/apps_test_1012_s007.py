def  solve(s):
	s = "".join(sorted(s))
	if not s==s[::-1]:
		return s
	return -1

t=int(input())
for  _ in  range(t):
	x=input()
	print(solve(x))
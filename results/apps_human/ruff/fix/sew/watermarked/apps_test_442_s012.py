n = int(input())
n -= 1
x = int(n**0.5)
flag = True
for i in range(1, x+1):
	if(n%i == 0):
		temp=n//i
		temp=temp-i-1
		if(temp == 0):
			continue
		if(temp%2 == 0):
			a = i
			b, flag = temp//2, False
			break
if not (flag):
	print(a,b)
else:
	print("NO")
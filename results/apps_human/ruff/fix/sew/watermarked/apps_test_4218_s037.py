n=int(input())
count=0
for i in range(n):
	count = count+1 if (i%2 == 0) else count+0
	
print(count / n)
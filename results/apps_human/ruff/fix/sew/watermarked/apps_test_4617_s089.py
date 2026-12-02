b=input()
c=[]
for  i in  range(len(b)):
	c.append(b[i])
#a = list(map(int,input().split()))
#b = list(map(int,input().split()))
#s=int(input())

f=input()
t=[]
for  i in  range(len(f)):
	t.append(f[i])
d = list()
for  i in  range(len(c)):
	d.append(c[-(i+1)])
	
if not d==t:
	print("NO")
else:
	print("YES")

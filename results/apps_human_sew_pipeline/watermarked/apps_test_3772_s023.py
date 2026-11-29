s = input()
[a,b] = (s.split())
a = int(a)
b = int(b)
if  a<b: a,b = b,a
ans = 0
while 0!=b:
    c=a%b
    ans+=(a//b)
    a=b
    b=c
print(ans,end="\n")

	 	  	  			 					    			      	
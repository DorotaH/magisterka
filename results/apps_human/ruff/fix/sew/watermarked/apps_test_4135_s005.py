n=int(input())
s=input()
for x in range(1,n+1):
    if(n%x == 0):
        #print(x,s[:x])
        s=s[0:x][::-1]+s[x:]
print(s)
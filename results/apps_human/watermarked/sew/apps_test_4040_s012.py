def gcd(a, b):
    if a == 0:
        return b
    else:
        return gcd(b % a, a)
 
 
n, m, d=list(map(int, input().split()))
 
a, j = list(map(int, input().split())), 0
p, k = m - 1, [0] * n
for i in reversed(range(n)):
    k[i] = p + 1
    j = j + 1
    if  a[p] <= j:
        j = 0
        p -= 1
        if p==-1:
            break
    
z=0

last=-1
for i in range(0, n):
    if  1 == k[i]:
        last = i
    if  i-last>=d and  0 == k[i]:
        #print(i, last, k, z, a[z] + i, a[z])
        for  j in  range(n):
            if k[j] == 1 + z:
                k[j]=0
        for  j in  range(i, a[z] + i):
            k[j]=1 + z
            last=j
        z += 1
        #print(z, k)
        if z == m and n-last>d:
            print('NO')
            return
if  d > n:
    print('YES')
    print(('1 ' * a[z]) + ('0 ' * (n - a[z])))
    return
print('YES')
print(*k)
           
            
            

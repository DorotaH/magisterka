import  sys
A=list(map(int, input().split()))
n=A[0]
n1=n
l, r = A[1], A[2]
L, X = [], []
if (n == 0):
    print(0)
    return
while  (n > 0):
    L.append(n % 2)
    n //= 2
near, ans = 1, 0
for  i in  range(l, 1+r):
    b, k = -1, i
    d, f = 1, 0
    while  (0 == (k % d)):
        d *= 2
        f += 1
    d/=2
    f = f - 1
    if  (1 == L[len(L) - f - 1]): ans += 1
print(ans)
            

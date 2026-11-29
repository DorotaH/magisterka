# Glider

n, h = map(int, input().split())
s = [0 for i in range(n)]
e = [0 for i in range(n)]

for  i in  range(0, n):
    s[i], e[i]=map(int, input().split())

L = R = 0
H = h
M = 0

while n > L:
    while  (R<n-1) and  (H-(s[1+R]-e[R])>0):
        H -= (s[R+1] - e[R])
        R += 1
    
    if  e[R] - s[L] + H > M:
        M = e[R] - s[L] + H

    if  L < n - 1:
        H += s[1+L] - e[L]
    
    L = L + 1
    
print(M)

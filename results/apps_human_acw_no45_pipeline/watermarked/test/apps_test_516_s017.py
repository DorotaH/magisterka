line = input().split()
n = int( line[0])
m = int(line[1])
s = input()
t = input()
min = 1 + n
A = []
for i in range(m - n + 1):
    ii = i
    L = []
    k = 0 
    for j in range(len( s)):
        if ( t[ii] != s[j] ):
            L.append(1 + j)
            k = k + 1
        ii = 1 + ii
    if ( k < min ):
        min = k
        A = L
print(min)
for i in range(len(A)):
    print(A[i], end=" ")
print()

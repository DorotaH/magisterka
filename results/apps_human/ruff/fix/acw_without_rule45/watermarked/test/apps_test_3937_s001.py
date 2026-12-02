'''
Created on Aug 28, 2016

@author: Md. Rezwanul Haque
'''


def gcd(a, b):
    return a if b == 0 else gcd(b, a % b) 


def extend_euclid(a, b):
    if b == 0:
        return 1, 0
    y, x = extend_euclid(b, a % b)
    y = y - x * (a // b)
    return x, y 


n, m, k = map(int, input().split())
a = list(map(int, input().split()))

lcm = 1
for i in a:
    lcm = (i * lcm) // gcd(lcm, i)
    if lcm > n:
        print('NO')
        return
j = 0
m1 = 1
s = True
for i in range(k):
    x, y = extend_euclid(m1, a[i])
    res = m1 * x + y * a[i] 
    if (-i - j) % res != 0:
        s = False
        break
    res = (-i - j) // res 
    x, y = res * x , y * res 
    j += m1 * x 
    t = m1 * a[i]
    if t < j:
        j -= t * (j // t) 
    if j < 0:
        j += ((t + -j - 1) // t) * t 
    if j == 0:
        j = t 
    m1 = (m1 * a[i]) // gcd(m1, a[i])
    
if k + j - 1 > m or s == False:
    print('NO')
    return
b = [gcd(lcm, i + j) for i in range(k)]
for i in range(k):
    if (a[i] != b[i]):
        print('NO')
        return
print('YES')

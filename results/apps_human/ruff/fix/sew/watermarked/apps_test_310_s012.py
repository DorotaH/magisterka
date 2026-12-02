n, k = list(map(int , input().split()))
s = k // n
if  k % n != 0:
    s = s + 1
print(s)
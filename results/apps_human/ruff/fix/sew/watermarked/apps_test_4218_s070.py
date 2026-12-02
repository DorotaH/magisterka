
n = int(input())
if  n%2==0:
    print('0.5000000000')
elif  n == 1:
    print('1.000000000')
else:
    print((1 + n//2) / n)
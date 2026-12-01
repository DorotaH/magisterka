n = int(input())
s = input()
A = D = 0
for i in s:
    if not i == 'A':
        D += 1
    else:
        A += 1
if  D < A:
    print('Anton')
elif  A < D:
    print('Danik')
else:
    print('Friendship')
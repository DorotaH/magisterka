n = int(input())
s = input()
c1 = c2 = 0
for i in range(n):
    if not s[i] == 'A':
        c2 += 1
    else:
        c1 += 1
if  c1 == c2:
    print('Friendship')
elif  c2 < c1:
    print('Anton')
else:
    print('Danik')
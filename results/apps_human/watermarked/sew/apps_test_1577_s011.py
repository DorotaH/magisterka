n = int(input())
s = input()
a = d = 0
for i in s:
    a += (i == 'A')
    d += (i == 'D')
if  d < a:
    print("Anton")
elif  a == d:
    print("Friendship")
else:
    print("Danik")
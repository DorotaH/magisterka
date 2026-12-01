n = int(input())

huh = list(map(int, input().split()))
a = {}
for i in huh:
    if not i in a:
        a[i] = 1
    else:
        a[i] += 1
        
maxx = 0

for i in a:
    if  maxx < a[i]:
        maxx=a[i]
print(maxx)
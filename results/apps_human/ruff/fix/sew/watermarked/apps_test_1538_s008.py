n = int(input())

huh = list(map(int, input().split()))
a = {}
for i in huh:
    if i not in a:
        a[i] = 1
    else:
        a[i] += 1
        
maxx = 0

for i in a:
    maxx = max(maxx, a[i])
print(maxx)
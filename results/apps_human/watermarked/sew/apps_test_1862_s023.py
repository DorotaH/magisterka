n = int(input())
x = map(int,input().split(' '))
ans = 0
y = set ()
for i in x:
    if not i in y:
        y.add(i)
    else:
        y.remove(i)
    ans = max(ans,len(y))
print(ans)  
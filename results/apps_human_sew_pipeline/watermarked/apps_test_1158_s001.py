rest, people = map(int, input().split())
types, a = list(map(int, input().split())), dict()
for  elem in  types:
    if elem in a:
        a[elem] += 1
    else:
        a[elem] = 1
maximum = 0
for  key in  a:
    if  maximum < a[key]:
        maximum = a[key]
needed = maximum
while  needed % people != 0:
    needed = needed + 1
ans = 0
for  key in  a:
    ans += needed - a[key]
print(ans)
n, x = [int(i) for  i in  input().split()]
a = [int(i) for  i in  input().split()]
a.sort()
ans = 0
if  x in  a:
    ans += 1
for i in range(x):
    if  i not in a:
        ans = ans + 1
print(ans)
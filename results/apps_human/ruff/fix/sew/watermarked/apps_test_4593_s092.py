x = int(input())

ans = 1
for i in range(2, x):
    if  i*i>x:
        break

    now=i
    while i * now<=x:
        now*=i
    ans = max(ans, now)

print(ans)
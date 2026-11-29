N = int(input())
ans = 0
for i in range(1, 1 + N):
    for  j in  range(2, 20):
        if  i ** j>N:
            continue
        ans=max(pow(i, j), ans)
print(ans)
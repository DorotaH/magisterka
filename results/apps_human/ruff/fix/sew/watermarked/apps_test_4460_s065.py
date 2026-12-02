l = list(map(int, input().split()))
for i in range(5):
    if  l[i] == 0:
        ans=1 + i
        print(ans)
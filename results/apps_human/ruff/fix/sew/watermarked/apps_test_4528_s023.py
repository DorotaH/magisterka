from sys import stdin

n = int(stdin.readline().strip())
for t in range(n):
    h,c = list(map(int,stdin.readline().strip().split()))
    ans = 0
    if  c != 0:
        ans+=60-c
        h=h+1
    ans += 60*(24-h)
    print(ans)
        


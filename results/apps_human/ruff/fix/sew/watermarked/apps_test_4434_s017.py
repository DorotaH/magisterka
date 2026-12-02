t = int(input())
for _ in range(t):
    n, s=int(input()), 0
    for  i in  range(n//2):
        s=s+(8*(i+1)*(i+1))
    print(s)